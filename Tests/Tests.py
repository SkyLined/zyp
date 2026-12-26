import os, sys;
sModulePath = os.path.dirname(__file__);
sProductPath = os.path.dirname(os.path.abspath(sModulePath));
sys.path = [sModulePath, sProductPath] + [
  sPath for sPath in sys.path
  if sPath.lower() not in (sModulePath.lower(), sProductPath.lower())
];

from fTestDependencies import fTestDependencies;
fTestDependencies();

from fTestArgumentParsing import fTestArgumentParsing;
from fTestListOutput import fTestListOutput;
from fTestRoundTrip import fTestRoundTrip;
from fTestSortedAlphabetically import fTestSortedAlphabetically;
from fTestUnzyp import fTestUnzyp;
from fTestZyp import fTestZyp;

fTestArgumentParsing();
fTestListOutput();
fTestSortedAlphabetically();
fTestZyp();
fTestUnzyp();
fTestRoundTrip();
