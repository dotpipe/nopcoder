class CompressionGovernor:
    def __init__(self):
        self.max_macros = 50

    def should_compress(self, cluster_count):
        return cluster_count > 10

    def prune(self, macros):

        if len(macros) <= self.max_macros:
            return macros

        # keep strongest macros only
        sorted_macros = sorted(
            macros.items(),
            key=lambda x: x[1]["strength"],
            reverse=True
        )

        return dict(sorted_macros[:self.max_macros])