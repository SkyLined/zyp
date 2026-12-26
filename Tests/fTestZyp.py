import os, tempfile, zipfile;

from ftxRunProgram import ftxRunProgram;
from mExitCodes import guExitCodeBadArgument, guExitCodeNothingToDo, guExitCodeSuccess;
from mHumanReadable import fsBytesToHumanReadableString;

def fTestZyp():
  (uExitCode, sOutput) = ftxRunProgram("zyp.py");
  assert uExitCode == guExitCodeBadArgument, sOutput;

  with tempfile.TemporaryDirectory() as sTemp:
    sInput = os.path.join(sTemp, "input.bin");
    sZip = os.path.join(sTemp, "output.zip");
    for sbData in (b"example data\0\xff", b""):
      with open(sInput, "wb") as oInput:
        oInput.write(sbData);
      (uExitCode, sOutput) = ftxRunProgram("zyp.py", "--verbose", sInput, sZip);
      assert uExitCode == guExitCodeSuccess, sOutput;
      with zipfile.ZipFile(sZip) as oZip:
        assert oZip.read("input.bin") == sbData;
        uCompressedSize = oZip.getinfo("input.bin").compress_size;
      assert "Added input.bin" in sOutput, sOutput;
      assert "=> %s" % fsBytesToHumanReadableString(uCompressedSize) in sOutput, sOutput;
      assert ("% of original size" in sOutput) == bool(sbData), sOutput;

    sEmptyFolder = os.path.join(sTemp, "empty");
    os.mkdir(sEmptyFolder);
    (uExitCode, sOutput) = ftxRunProgram("zyp.py", sEmptyFolder, sZip);
    assert uExitCode == guExitCodeNothingToDo, sOutput;
    assert "% of original size" not in sOutput, sOutput;
    with zipfile.ZipFile(sZip) as oZip:
      assert oZip.namelist() == [];

    sNested = os.path.join(sTemp, "nested");
    os.makedirs(sNested);
    sNestedFile = os.path.join(sNested, "wildcard.bin");
    with open(sNestedFile, "wb") as oNested:
      oNested.write(b"wildcard data");
    (uExitCode, sOutput) = ftxRunProgram(
      "zyp.py",
      os.path.join(sNested, "*.bin"),
      sZip,
    );
    assert uExitCode == guExitCodeSuccess, sOutput;
    with zipfile.ZipFile(sZip) as oZip:
      assert oZip.read("wildcard.bin") == b"wildcard data";
