from pymongo import MongoClient
from bson.objectid import ObjectId

class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password):
        # Connection Variables
        USER = username
        PASS = password
        HOST = 'localhost'
        PORT = 27017
        DB = 'AAC'
        COL = 'animals'
        
        # Initialize Connection
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER, PASS, HOST, PORT))
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    def create(self, data):
        """ Implements the C in CRUD """
        if data is not None:
            insert_result = self.collection.insert_one(data) 
            return True if insert_result.acknowledged else False
        else:
            raise Exception("Nothing to save, because data parameter is empty")

    def read(self, query):
        """ Implements the R in CRUD """
        if query is not None:
            cursor = self.collection.find(query)
            return list(cursor)
        else:
            print("Nothing to search, because query parameter is empty")
            return []

    def update(self, query, update_data):
        """ Implements the U in CRUD """
        if query is not None and update_data is not None:
            # update_many handles one or more documents
            # we use "$set" to ensure we only change the specified fields
            result = self.collection.update_many(query, {"$set": update_data})
            return result.modified_count
        else:
            raise Exception("Query or update_data parameters are empty")

    def delete(self, query):
        """ Implements the D in CRUD """
        if query is not None:
            # delete_many handles one or more documents
            result = self.collection.delete_many(query)
            return result.deleted_count
        else:
            raise Exception("Query parameter is empty")