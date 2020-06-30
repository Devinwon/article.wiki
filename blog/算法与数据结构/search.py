def search(sourceLst,target):
	'''
	在sourceLst中查找目标元素target,
	找到返回target在sourceLst中位置，
	没有找到就返回-1
	'''
	for inx,item in enumerate(sourceLst):
		if item==target:
			return inx
	return -1


def search2(sourceLst,target):
	'''
	在sourceLst中添加目标哨兵
	确保能够找到，比较元素位置是否在有效范围内
	'''
	valid_max_inx=len(sourceLst)-1
	found_inx=0
	for inx,item in enumerate(sourceLst.append(target)):
		if item==target:
			found_inx=inx
			break
	if found_inx>valid_max_inx:
		return -1
	else:
		return found_inx
