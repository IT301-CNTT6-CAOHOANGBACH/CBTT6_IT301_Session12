from ctdl import LinkedStack


def chuan_hoa_bien_so(bien_so):
    if not isinstance(bien_so, str):
        return ""
    return "".join(
        ky_tu for ky_tu in bien_so.strip().upper()
        if not ky_tu.isspace() and ky_tu not in ".-"
    )


class LichSac:
    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def dat_lich(self, bien_so):
        bien_so = chuan_hoa_bien_so(bien_so)
        if bien_so == "":
            return False
        for bien_so_da_co in self.ds_lich:
            if bien_so_da_co == bien_so:
                return False

        self._lich_su.push(list(self.ds_lich))
        self._lam_lai.clear()
        self.ds_lich.append(bien_so)
        return True

    def huy_lich(self, bien_so):
        bien_so = chuan_hoa_bien_so(bien_so)
        for index in range(len(self.ds_lich)):
            if self.ds_lich[index] == bien_so:
                self._lich_su.push(list(self.ds_lich))
                self._lam_lai.clear()
                del self.ds_lich[index]
                return True
        return False

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return False
        self._lam_lai.push(list(self.ds_lich))
        self.ds_lich = self._lich_su.pop()
        return True

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return False
        self._lich_su.push(list(self.ds_lich))
        self.ds_lich = self._lam_lai.pop()
        return True
