head = [None, None]


# リストの内容を表示する
def listshow():
	cur = head[1]
	while cur is not None:
		print(cur[0])
		cur = cur[1]


def listappend(n, v):
	cur = head
	for i in range(n):  # n=0の時、動作しない
		if cur is None:
			print('リストの長さが n よりも小さいため，操作を実行できません')
			return
		cur = cur[1]  # 次の場所へ移動
	if cur is None:
		print('リストの長さが n よりも小さいため，操作を実行できません')
		return
	tmp = [v, cur[1]]  # 入れる値を入力、そして次の連結先へのアドレスを移す
	cur[1] = tmp  # ここで挿入
	print('リストの %i 番目に %i を追加しました' % (n, v))


# 連結リストの n 番目の要素を削除する関数 listrm を書く
def listrm(n):
	cur = head
	if n != 0:
		for i in range(n):
			if cur is None:
				print('リストの長さが n よりも小さいため，操作を実行できません')
				return
			cur = cur[1]  # 次の場所へ移動
		if cur is None or cur[1] is None:
			print('削除先が見当たりません。')
			return
		tmp1 = cur[1]
		tmp2 = tmp1[1]
		cur[1] = tmp2
		print("%d番目の項目を削除しました。" % n)
	else:
		if head[1] is None:
			print('リストが空のため，削除できません')
			return
		head[1] = head[1][1]
		print('0 番目の要素を削除しました')
		return


# 連結リストを逆順にする関数 listrev を書く
def listreverse():
	cur = head[1]
	tmp_list = []
	while cur is not None:
		tmp_list.append(cur[0])
		cur = cur[1]

	while head[1] is not None:
		listrm(0)

	for i in range(len(tmp_list)):
		listappend(i, tmp_list[len(tmp_list) - 1 - i])


print('初期状態（何も表示されない）')
listshow()

print('先頭（0番目）に5を追加')
listappend(0, 5)

print('先頭（0番目）に1を追加')
listappend(0, 1)

print('2番目に30を追加')
listappend(2, 30)

print('1番目に7を追加')
listappend(1, 7)

listappend(2, 8)

listshow()
listrm(1)
listshow()
listreverse()
listshow()
