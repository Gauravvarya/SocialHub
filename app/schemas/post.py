from pydantic import BaseModel,Field
class postcreate(BaseModel):
    title: str
    content: str=Field(min_length=10, max_length=200, description="Content of the post")
    published: bool = True