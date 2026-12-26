import os, subprocess, sys;

def ftxRunProgram(sProgram, *asArguments):
  sProductFolder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)));
  oResult = subprocess.run(
    [sys.executable, os.path.join(sProductFolder, sProgram)] + list(asArguments),
    cwd = sProductFolder,
    stdout = subprocess.PIPE,
    stderr = subprocess.STDOUT,
    timeout = 60,
  );
  return (
    oResult.returncode,
    oResult.stdout.decode("utf-8", "replace"),
  );
