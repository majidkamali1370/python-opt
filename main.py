import os
import glob
import pprint
import util
import timeit
from datetime import timedelta
import features as F
import params as P


def main():
  benchmarks = [
    "BT", "CG", "DC", "EP", "FT", "IS", "LU", "MG", "SP", "UA"
    ]
  classes = [
    "S", "W", "A", "B", "C", "D", "E"
    ]
  all_features = []

  util.clean_benchmarks(P.NPB_BASE)

  start = timeit.default_timer()

  for bm in benchmarks:
    for cls in classes:
      util.make_benchmark(P.NPB_BASE, bm, cls)
      path = P.NPB_BASE + bm + "/*.ll"

      for file in glob.glob(path):
        filename = os.path.basename(file)
        features = F.Features(file).get_features()
        features["benchmark"] = f"NPB-{bm}-{cls}-{filename}"
        features["estimated_problem_size"] = util.estimated_problem_size(bm, cls)

        print("\nFeatures :")
        pprint.pprint(features)
        all_features.append(features)

  util.clean_benchmarks(P.NPB_BASE)
  util.write_csv(all_features, P.CSV_FILE)

  end = timeit.default_timer()

  print(f"\nElapsed time: {timedelta(seconds=end-start)}\n")


if __name__ == "__main__":
  main()
