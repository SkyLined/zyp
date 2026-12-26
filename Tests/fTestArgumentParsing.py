import os, sys, tempfile;
from unittest.mock import MagicMock, patch;

from fatsArgumentLowerNameAndValue import fatsArgumentLowerNameAndValue;
from mExitCodes import guExitCodeBadArgument, guExitCodeSuccess;

def fTestArgumentParsing():
  asArguments = ["zyp.py", "input.txt", "-V", "--List", "/option=Value", "--", "-literal"];
  with patch.object(sys, "argv", asArguments):
    atsArguments = fatsArgumentLowerNameAndValue();
  assert atsArguments == [
    ("input.txt", None, "input.txt"),
    ("-V", "v", None),
    ("--List", "list", None),
    ("/option=Value", None, "/option=Value"),
    ("-literal", None, "-literal"),
  ], repr(atsArguments);
  assert asArguments == ["zyp.py", "input.txt", "-V", "--List", "/option=Value", "--", "-literal"];
  with tempfile.TemporaryDirectory() as sTemp:
    sPath = os.path.join(sTemp, "arguments.txt");
    with open(sPath, "wb") as oFile:
      oFile.write(b"\xff");
    with (
      patch.object(sys, "argv", ["zyp.py", "--arguments=" + sPath]),
      patch("fatsArgumentLowerNameAndValue.oConsole.fOutput") as fOutput,
    ):
      try:
        fatsArgumentLowerNameAndValue();
      except SystemExit as oException:
        assert oException.code == guExitCodeBadArgument;
      else:
        raise AssertionError("Invalid UTF-8 argument file was accepted");
      assert any("UTF-8" in str(oCall) for oCall in fOutput.call_args_list);

    oLicense = MagicMock();
    oLicense.asProductNames = ["zyp"];
    oLicense.uLicensedInstances = 1;
    with (
      patch.object(sys, "argv", ["zyp.py", "--license-load-file=" + sPath]),
      patch("fatsArgumentLowerNameAndValue.oConsole.fOutput"),
      patch("fatsArgumentLowerNameAndValue.faoGetLicensesFromFile", return_value = [oLicense]) as fLoadLicenses,
    ):
      try:
        fatsArgumentLowerNameAndValue();
      except SystemExit as oException:
        assert oException.code == guExitCodeSuccess;
      else:
        raise AssertionError("Loading licenses did not exit");
      fLoadLicenses.assert_called_once_with(sPath);
      oLicense.fWriteToRegistry.assert_called_once_with();
