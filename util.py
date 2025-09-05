import csv
import re
import subprocess
import features as F
import params as P


def filter_output(ll_file_path, opt_pass, regex, callback, debug=False):
  cmd = [P.OPT_PATH, "-passes", opt_pass, "-disable-output", "-stats", ll_file_path]
  output = subprocess.run(cmd, capture_output=True, text=True)
  pattern = re.compile(regex)

  for line in output.stderr.split('\n'):
    match = pattern.match(line)

    if match:
      if debug:
        print(">> " + line)
      callback(match)
    elif debug:
      print("   " + line)


def make_benchmark(cwd, bm, c):
  cmd = ["make", bm, f"CLASS={c}"]
  subprocess.run(cmd, cwd=cwd)


def clean_benchmarks(cwd):
  cmd = ["make", "clean"]
  subprocess.run(cmd, cwd=cwd)


def write_csv(all_features, output_path):
  keys = ["benchmark", "estimated_problem_size"] + F.Features.get_features_list()

  with open(output_path, 'w', newline='') as output_file:
    dict_writer = csv.DictWriter(output_file, keys)
    dict_writer.writeheader()
    dict_writer.writerows(all_features)

def estimated_problem_size(benchmark, clazz):
  # data is populated based on this link:
  # https://www.nas.nasa.gov/software/npb_problem_sizes.html

  data = {
    "CG": {
      "S": 1400 * 15,
      "W": 7000 * 15,
      "A": 14000 * 15,
      "B": 75000 * 75,
      "C": 150_000 * 75,
      "D": 1_500_000 * 100,
      "E": 9_000_000 * 100,
      "F": 54_000_000 * 100,
    },
    "EP": {
      "S": 2 ** 24,
      "W": 2 ** 25,
      "A": 2 ** 28,
      "B": 2 ** 30,
      "C": 2 ** 32,
      "D": 2 ** 36,
      "E": 2 ** 40,
      "F": 2 ** 44,
    },
    "FT": {
      "S": 64 * 64 * 64 * 6,
      "W": 128 * 128 * 32 * 6,
      "A": 256 * 256 * 128 * 6,
      "B": 512 * 256 * 256 * 20,
      "C": 512 * 512 * 512 * 20,
      "D": 2048 * 1024 * 1024 * 25,
      "E": 4096 * 2048 * 2048 * 25,
      "F": 8192 * 4096 * 4096 * 25,
    },
    "IS": {
      "S": 2 ** 16,
      "W": 2 ** 20,
      "A": 2 ** 23,
      "B": 2 ** 25,
      "C": 2 ** 27,
      "D": 2 ** 31,
      "E": 2 ** 35,
      "F": 0,
    },
    "MG": {
      "S": 32 ** 3 * 4,
      "W": 128 ** 3 * 4,
      "A": 256 ** 3 * 4,
      "B": 256 ** 3 * 20,
      "C": 512 ** 3 * 20,
      "D": 1024 ** 3 * 50,
      "E": 2048 ** 3 * 50,
      "F": 4096 ** 3 * 50,
    },
    "BT": {
      "S": 12 ** 3 * 60,
      "W": 24 ** 3 * 200,
      "A": 64 ** 3 * 200,
      "B": 102 ** 3 * 200,
      "C": 162 ** 3 * 200,
      "D": 408 ** 3 * 250,
      "E": 1020 ** 3 * 250,
      "F": 2560 ** 3 * 250,
    },
    "LU": {
      "S": 12 ** 3 * 50,
      "W": 33 ** 3 * 300,
      "A": 64 ** 3 * 250,
      "B": 102 ** 3 * 250,
      "C": 162 ** 3 * 250,
      "D": 408 ** 3 * 300,
      "E": 1020 ** 3 * 300,
      "F": 2560 ** 3 * 300,
    },
    "SP": {
      "S": 12 ** 3 * 100,
      "W": 33 ** 3 * 400,
      "A": 64 ** 3 * 400,
      "B": 102 ** 3 * 400,
      "C": 162 ** 3 * 400,
      "D": 408 ** 3 * 500,
      "E": 1020 ** 3 * 500,
      "F": 2560 ** 3 * 500,
    },
    "UA": {
      "S": (250 + 11600) * 50,
      "W": (700 + 26700) * 100,
      "A": (2400 + 92700) * 200,
      "B": (8800 + 334_600) * 200,
      "C": (33500 + 1_262_100) * 200,
      "D": (515_000 + 19_500_000) * 200,
      "E": 0,
      "F": 0,
    },
    "DC": {
      "S": 10 ** 3 * 5,
      "W": 10 ** 5 * 10,
      "A": 10 ** 6 * 15,
      "B": 10 ** 7 * 20,
      "C": 0,
      "D": 0,
      "E": 0,
      "F": 0,
    }
  }

  try:
    return data[benchmark][clazz]
  except:
    return 0
