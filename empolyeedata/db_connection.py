import pymongo

url='mongodb+srv://badgujarjayesh02:6Rn7Z6gHzdKVYwml@cluster0.n8grawl.mongodb.net'
client=pymongo.MongoClient(url)
db=client['assessment_db']