"""
 get data -> save data -> retrieve data
"""

def receive(data):
	"""
	receive data from a source. u know about info sources
	:param data: string for now. will have adapters
	:return: void
	"""
	remember(data)


def relay(information, relayer):
	relayer(information)



storage:list[str] = []

def remember(data):
	"""
	persist the data after making associations (relate data). u know about the storage
	:param data:
	:return:
	"""
	global storage
	storage.append(data)


def retrieve(query):
	global storage
	results = []
	for data in storage:
		if query in data:
			results.append(data)
	return results


# func relateData() {
#
# }
#
# func reasonData() {
#
# }
#
# func relearnData() {
#
# }
#
# func reviewData() {
#
# }


if __name__ == '__main__':
	receive("Hello, world")
	receive("The sky is blue")
	receive("Brian is a memory system")

	relay(retrieve("hello"), print)
	relay(retrieve("sky"), print)
	relay(retrieve("Brian"), print)
