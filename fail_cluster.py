import hashlib
import re


class FailureCluster:
    def __init__(self):
        self.clusters = {}

    def _norm(self, e):
        if not e:
            return "no_error"

        e = e.lower()
        e = re.sub(r"\d+", "NUM", e)
        return e

    def signature(self, e):
        return hashlib.md5(self._norm(e).encode()).hexdigest()[:12]

    def assign(self, e):

        sig = self.signature(e)

        for cid, c in self.clusters.items():
            if sig in c["members"]:
                return cid

        self.clusters[sig] = {
            "prototype": self._norm(e),
            "members": {sig}
        }

        return sig

    def similar(self, e):
        sig = self.signature(e)

        for cid, c in self.clusters.items():
            if sig in c["members"]:
                return cid, c["members"]

        return None, set()