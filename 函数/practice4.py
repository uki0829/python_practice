def make_album(singer, album, song_num=None):
    info = {"name": singer.title(), "album_name": album.title()}
    if song_num:
        info["song_num"] = song_num
    return info


artist = make_album("drake", "ll")
print(artist)
artist_2 = make_album("taylor swift", "1987", song_num=20)
print(artist_2)
