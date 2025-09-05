import util
import re
import sys

class Features:
  def __init__(self, ll_file_name):
    self.ll_file = ll_file_name
    self.features = dict()


  def get_features(self):
    loops = self.feature_num_loops()
    self.feature_max_loop_nest(loops)
    self.feature_num_branch()
    self.feature_num_float_ops()
    self.feature_num_int_ops()
    self.feature_mem_access()
    self.feature_total_instructions_count()
    self.feature_parallel_constructs_omp()

    return self.features


  def get_features_list():
    return [f for f in dir(Features("")) if f.startswith("feature_")]

  def feature_num_loops(self):
    loops = []

    def handle_match(match: re.Match):
      loops.append(int(match.group(1)))

    util.filter_output(self.ll_file, 'print<loopnest>', r".*Depth=(\d+).*", handle_match)
    print("loops found =", loops)
    self.features[sys._getframe().f_code.co_name] = len(loops)
    return loops


  def feature_max_loop_nest(self, loops):
    if loops:
      self.features[sys._getframe().f_code.co_name] = max(loops)


  def feature_num_branch(self):
    br_insts = []

    def handle_match(match: re.Match):
      br_insts.append(int(match.group(1)))

    util.filter_output(self.ll_file, "instcount", r"\s*(\d+) instcount - Number of (Br|Call|Ret) insts", handle_match)
    print("branch ops found =", br_insts)
    self.features[sys._getframe().f_code.co_name] = sum(br_insts)


  def feature_num_float_ops(self):
    f_insts = []

    def handle_match(match: re.Match):
      f_insts.append(int(match.group(1)))

    util.filter_output(self.ll_file, "instcount", r"\s*(\d+) instcount - Number of F\w+ insts", handle_match)
    print("float ops found =", f_insts)
    self.features[sys._getframe().f_code.co_name] = sum(f_insts)


  def feature_num_int_ops(self):
    i_insts = []

    def handle_match(match: re.Match):
      i_insts.append(int(match.group(1)))

    util.filter_output(self.ll_file, "instcount", r"\s*(\d+) instcount - Number of (AShr|Add|And|GetElementPtr|Icmp" +
                  r"|InsertElement|LShr|Mul|Or|SDiv|SExt|SIToFP|Shl|Shr|Sub|Trunc|Xor) insts", handle_match)
    print("int ops found =", i_insts)
    self.features[sys._getframe().f_code.co_name] = sum(i_insts)


  def feature_mem_access(self):
    loads = []
    stores = []

    def handle_match_load(match: re.Match):
      loads.append(int(match.group(1)))

    def handle_match_store(match: re.Match):
      stores.append(int(match.group(1)))

    util.filter_output(self.ll_file, "print<func-properties>", r"LoadInstCount: (\d+)", handle_match_load)
    util.filter_output(self.ll_file, "print<func-properties>", r"StoreInstCount: (\d+)", handle_match_store)
    print("Memory loads =", loads)
    print("Memory stores =", stores)
    self.features[sys._getframe().f_code.co_name] = sum(loads) + sum(stores)


  def feature_total_instructions_count(self):
    insts = []

    def handle_match(match: re.Match):
      insts.append(int(match.group(1)))

    util.filter_output(self.ll_file, "print<func-properties>", r"TotalInstructionCount: (\d+)", handle_match)
    print("Total instructions =", insts)
    self.features[sys._getframe().f_code.co_name] = sum(insts)


  def feature_parallel_constructs_omp(self):
    parallel = [ 0 ]

    def handle_match(match: re.Match):
      parallel[0] += 1

    util.filter_output(self.ll_file, "print-callgraph", r".*__kmpc_fork_call.*", handle_match)
    self.features[sys._getframe().f_code.co_name] = parallel[0]
