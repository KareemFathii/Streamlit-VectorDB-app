from qdrant_client import QdrantClient 
from qdrant_client.http.models import Distance , VectorParams


class VectorDB:
    def __init__(self) :
        self.client = QdrantClient(host="localhost" , port="6333")
        self.collection_name = "my_collection"
        self.vector_size= 384
        
        self.setup_collection() 
        
    def setup_collection(self):
        if not self.client.collection_exists(self.collection_name):
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=self.vector_size ,
                    distance=Distance.COSINE)
                )
            
    def insert_data(self,vectors,payloads,ids):
        self.client.upsert(
            collection_name=self.collection_name,
            points=[{
                "id":id,
                "vector":vector,
                "payload":payload,
            } for id , vector ,payload in zip(ids, vectors, payloads)]
    )
    def search(self, query_vector, limit=3):
        return self.client.query_points(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=limit,
            with_payload=True
        ).points
        

