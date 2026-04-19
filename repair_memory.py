class RepairMemory:
    """
    Now includes predictive failure prevention.
    """

    def __init__(self):
        self.memory = {}
        self.prevention = {}   # cluster_id -> fixes

    # =====================================================
    # STORE FAILURE + FIX
    # =====================================================
    def record(self, error_log, broken_code, fixed_code, language, cluster_id):

        if cluster_id not in self.prevention:
            self.prevention[cluster_id] = []

        self.prevention[cluster_id].append({
            "language": language,
            "broken": broken_code,
            "fixed": fixed_code
        })
    
    def predict_fix(self, error_log, language, cluster_engine):

        cluster_id = cluster_engine.assign(error_log)

        fixes = self.prevention.get(cluster_id, [])

        for f in fixes:
            if f["language"] == language:
                return f["fixed"]

        return None
    
    # =====================================================
    # LOOKUP KNOWN FIX
    # =====================================================
    def lookup(self, error_log, language):

        signature = self._signature(error_log)

        entries = self.memory.get(signature, [])

        for e in entries:
            if e["language"] == language:
                return e["fixed"]

        return None

    # =====================================================
    # ERROR SIGNATURE NORMALIZATION
    # =====================================================
    def _signature(self, error_log):
        """
        Compress error into reusable pattern key.
        """

        if not error_log:
            return "no_error"

        # simple normalization (can be upgraded later to embedding clustering)
        return error_log.strip().split("\n")[0][:120]