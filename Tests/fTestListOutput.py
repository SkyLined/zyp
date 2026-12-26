from faxListOutput import faxListOutput;
from mColorsAndChars import COLOR_DIM, COLOR_INFO, COLOR_NORMAL;

def fTestListOutput():
  for (asInput, sJoiner, sExpected) in (
    (["one"], "and", "one"),
    (["one", "two"], "and", "one and two"),
    (["one", "two", "three"], "or", "one, two, or three"),
  ):
    axOutput = faxListOutput(asInput, sJoiner);
    sOutput = "".join(x for x in axOutput if isinstance(x, str));
    assert sOutput == sExpected, "%s != %s" % (repr(sOutput), repr(sExpected));
    assert [x for x in axOutput if x == COLOR_INFO] == [COLOR_INFO] * len(asInput);

  axOutput = faxListOutput(["one", "two", "three"], "and", a0sImportantData = ["two"]);
  assert axOutput == [
    COLOR_DIM, "one", COLOR_NORMAL, ", ",
    COLOR_INFO, "two", COLOR_NORMAL, ", ", "and ",
    COLOR_DIM, "three", COLOR_NORMAL,
  ];
  assert faxListOutput(["one"], "and", a0sImportantData = [])[0] == COLOR_DIM;
  for (asData, asImportantData) in (([1], ["1"]), (["1"], [1])):
    try:
      faxListOutput(asData, "and", a0sImportantData = asImportantData);
    except AssertionError:
      pass;
    else:
      raise AssertionError("Non-string list items should be rejected");
