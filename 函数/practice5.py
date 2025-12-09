def make_album(singer, album, song_num=None):
    info = {"name": singer.title(), "album_name": album.title()}
    if song_num:
        info["song_num"] = song_num
    return info


while True:
    print("Please enter singer's name:")
    print("Please specify the album name:")
    print("You can also ask how many songs in the album")
    print("Type 'q' to quit")

    singer_name = input("Singer name:")
    if singer_name == "q":
        break
    album_name = input("Album name:")
    if album_name == "q":
        break
    song_num = input("song number:")
    if song_num == "0":
        break
    info_complete = make_album(singer_name.title(), album_name.title(), song_num)
    print(f"{info_complete}")
