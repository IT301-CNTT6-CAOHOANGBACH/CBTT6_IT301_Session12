def bo_phien_xong(ds_phien):
    ket_qua = []
    for phien in ds_phien:
        if phien.get("trang_thai") != "xong":
            ket_qua.append(phien)
    return ket_qua


def ai_loc_phien(ds_phien):
    return bo_phien_xong(ds_phien)


def ai_dem_theo_trang_thai(ds_phien):
    ket_qua = []
    for phien in ds_phien:
        trang_thai = phien.get("trang_thai")
        vi_tri = -1
        index = 0
        while index < len(ket_qua):
            if ket_qua[index][0] == trang_thai:
                vi_tri = index
                break
            index += 1
        if vi_tri == -1:
            ket_qua.append([trang_thai, 1])
        else:
            ket_qua[vi_tri][1] += 1
    return ket_qua


def ai_thong_ke(ds_phien):
    return ai_dem_theo_trang_thai(ds_phien)
