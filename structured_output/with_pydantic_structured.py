from typing import Optional
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from typing_extensions import Annotated, TypedDict,Literal
from pydantic import BaseModel, Field

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-120b")


class Review(BaseModel):
    """Structured extraction of a product review."""
    
    summary: str = Field(description="A brief summary of the review")
    sentiment: Literal['pos','neg'] = Field(description="Return sentiment of the review either negative or positive")
    key_themes: list[str] = Field(description="write down all the key themes discussed in the review")
    pros: Optional[list[str]] = Field(description="write down all the pros in the list")
    cons: Optional[list[str]] = Field(description="write down all the cons in the list")
 

structured_model = model.with_structured_output(Review)

result = structured_model.invoke(
    """
    I recently upgraded to the Samsung Galaxy S24 Ultra, and I must say, it’s an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes everything lightning-fast—whether I’m gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.

    The S-Pen integration is a great touch for note-taking and quick sketches, though I don't use it often. What really blew me away is the 200MP camera—the night mode is stunning, capturing crisp, vibrant images even in low light. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.

    However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung’s One UI still comes with bloatware—why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.

    Pros:
    Insanely powerful processor (great for gaming and productivity)
    Stunning 200MP camera with incredible zoom capabilities
    Long battery life with fast charging
    S-Pen support is unique and useful

    Cons:
    Bulky and heavy—not great for one-handed use
    Bloatware still exists in One UI
    Expensive compared to competitors""")

print(result.summary)