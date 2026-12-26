import io, os, tempfile, zipfile;

from ftxRunProgram import ftxRunProgram;
from mExitCodes import guExitCodeSuccess;

def fTestRoundTrip():
  with tempfile.TemporaryDirectory() as sTemp:
    sInput = os.path.join(sTemp, "input.bin");
    sZip = os.path.join(sTemp, "archive.zip");
    sOutputFolder = os.path.join(sTemp, "output");
    sbInput = bytes(range(256)) + b"\0zip round trip\xff";
    with open(sInput, "wb") as oInput:
      oInput.write(sbInput);

    (uExitCode, sOutput) = ftxRunProgram("zyp.py", sInput, sZip);
    assert uExitCode == guExitCodeSuccess, sOutput;
    (uExitCode, sOutput) = ftxRunProgram("unzyp.py", sZip, sOutputFolder);
    assert uExitCode == guExitCodeSuccess, sOutput;
    with open(os.path.join(sOutputFolder, "input.bin"), "rb") as oOutput:
      sbOutput = oOutput.read();
    assert sbOutput == sbInput, "ZIP round trip changed the file contents";

    sSource = os.path.join(sTemp, "source");
    os.makedirs(os.path.join(sSource, "nested"));
    oNestedZipData = io.BytesIO();
    with zipfile.ZipFile(oNestedZipData, "w") as oNestedZip:
      oNestedZip.writestr("inside.txt", b"nested archive");
    dsData_by_sName = {
      "binary.bin": bytes(range(256)),
      "empty.txt": b"",
      "nested/data.txt": b"nested file",
      "nested/archive.zip": oNestedZipData.getvalue(),
    };
    for (sName, sbData) in dsData_by_sName.items():
      with open(os.path.join(sSource, *sName.split("/")), "wb") as oFile:
        oFile.write(sbData);
    sZip = os.path.join(sSource, "output.zip");
    (uExitCode, sOutput) = ftxRunProgram("zyp.py", sInput, sZip);
    assert uExitCode == guExitCodeSuccess, sOutput;
    (uExitCode, sOutput) = ftxRunProgram("zyp.py", "--verbose", sSource, sZip);
    assert uExitCode == guExitCodeSuccess, sOutput;
    with zipfile.ZipFile(sZip) as oZip:
      assert {oInfo.filename for oInfo in oZip.infolist() if not oInfo.is_dir()} == set(dsData_by_sName);
      for (sName, sbExpectedData) in dsData_by_sName.items():
        assert oZip.read(sName) == sbExpectedData, sName;

    sOutputFolder = os.path.join(sTemp, "multi-output");
    (uExitCode, sOutput) = ftxRunProgram("unzyp.py", "--verbose", sZip, sOutputFolder);
    assert uExitCode == guExitCodeSuccess, sOutput;
    for (sName, sbExpectedData) in dsData_by_sName.items():
      with open(os.path.join(sOutputFolder, *sName.split("/")), "rb") as oFile:
        assert oFile.read() == sbExpectedData, sName;
    assert not os.path.exists(os.path.join(sOutputFolder, "nested", "inside.txt"));

    dsData_by_sName["nested/data.txt"] = b"updated nested file";
    del dsData_by_sName["empty.txt"];
    dsData_by_sName["new.txt"] = b"new file";
    os.remove(os.path.join(sSource, "empty.txt"));
    for sName in ("nested/data.txt", "new.txt"):
      with open(os.path.join(sSource, *sName.split("/")), "wb") as oFile:
        oFile.write(dsData_by_sName[sName]);
    (uExitCode, sOutput) = ftxRunProgram("zyp.py", "--verbose", sSource, sZip);
    assert uExitCode == guExitCodeSuccess, sOutput;
    with zipfile.ZipFile(sZip) as oZip:
      assert {oInfo.filename for oInfo in oZip.infolist() if not oInfo.is_dir()} == set(dsData_by_sName);
      for (sName, sbExpectedData) in dsData_by_sName.items():
        assert oZip.read(sName) == sbExpectedData, sName;
    sUpdatedOutputFolder = os.path.join(sTemp, "updated-output");
    (uExitCode, sOutput) = ftxRunProgram("unzyp.py", sZip, sUpdatedOutputFolder);
    assert uExitCode == guExitCodeSuccess, sOutput;
    for (sName, sbExpectedData) in dsData_by_sName.items():
      with open(os.path.join(sUpdatedOutputFolder, *sName.split("/")), "rb") as oFile:
        assert oFile.read() == sbExpectedData, sName;
    assert not os.path.exists(os.path.join(sUpdatedOutputFolder, "empty.txt"));
