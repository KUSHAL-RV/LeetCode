import pickle
import base64

class Codec:

    def serialize(self, root):
        return base64.b64encode(pickle.dumps(root)).decode()

    def deserialize(self, data):
        return pickle.loads(base64.b64decode(data))