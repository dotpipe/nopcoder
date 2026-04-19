from collections import defaultdict


class OpcodeCluster:
    def __init__(self):
        self.clusters = []

    def similarity(self, a, b):
        return (
            a["op_pattern"] == b["op_pattern"]
            or a["length"] == b["length"]
        )

    def add(self, fingerprint):

        for cluster in self.clusters:
            if self.similarity(cluster[0], fingerprint):
                cluster.append(fingerprint)
                return

        self.clusters.append([fingerprint])