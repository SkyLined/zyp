import os, tempfile, zipfile;

from ftxRunProgram import ftxRunProgram;
from mExitCodes import guExitCodeBadArgument, guExitCodeNothingToDo, guExitCodeSuccess;

def fTestUnzyp():
  (uExitCode, sOutput) = ftxRunProgram("unzyp.py");
  assert uExitCode == guExitCodeBadArgument, sOutput;

  with tempfile.TemporaryDirectory() as sTemp:
    sZip = os.path.join(sTemp, "input.zip");
    sOutputFolder = os.path.join(sTemp, "output");
    dsData_by_sName = {
      "folder/first.bin": b"first\0",
      "folder/second.bin": b"second\xff",
    };
    with zipfile.ZipFile(sZip, "w", zipfile.ZIP_DEFLATED) as oZip:
      oZip.writestr("folder/", b"");
      for (sName, sbData) in dsData_by_sName.items():
        oZip.writestr(sName, sbData);

    (uExitCode, sOutput) = ftxRunProgram("unzyp.py", "--list", sZip);
    assert uExitCode == guExitCodeSuccess, sOutput;
    assert "first.bin" in sOutput and "second.bin" in sOutput, sOutput;
    assert not os.path.exists(sOutputFolder);

    (uExitCode, sOutput) = ftxRunProgram("unzyp.py", "--verbose", sZip, sOutputFolder);
    assert uExitCode == guExitCodeSuccess, sOutput;
    for (sName, sbExpectedData) in dsData_by_sName.items():
      with open(os.path.join(sOutputFolder, *sName.split("/")), "rb") as oOutput:
        sbOutput = oOutput.read();
      assert sbOutput == sbExpectedData, "%s: extracted data differs" % sName;

    sInvalidZip = os.path.join(sTemp, "invalid.zip");
    with open(sInvalidZip, "wb") as oInvalidZip:
      oInvalidZip.write(b"not a zip file");
    (uExitCode, sOutput) = ftxRunProgram("unzyp.py", sInvalidZip, sOutputFolder);
    assert uExitCode == guExitCodeBadArgument, sOutput;

    sEmptyZip = os.path.join(sTemp, "empty.zip");
    sEmptyOutput = os.path.join(sTemp, "empty-output");
    with zipfile.ZipFile(sEmptyZip, "w"):
      pass;
    (uExitCode, sOutput) = ftxRunProgram("unzyp.py", "--list", sEmptyZip);
    assert uExitCode == guExitCodeSuccess, sOutput;
    (uExitCode, sOutput) = ftxRunProgram("unzyp.py", sEmptyZip, sEmptyOutput);
    assert uExitCode == guExitCodeNothingToDo, sOutput;
    assert os.path.isdir(sEmptyOutput) and not os.listdir(sEmptyOutput);
