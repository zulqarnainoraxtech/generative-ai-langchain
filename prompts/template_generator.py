from langchain_core.prompts import PromptTemplate

templete = PromptTemplate(
    template="""You are an expert assistant. Please provide an explanation for the following topic:
Topic: {user_prompt}

Please follow these constraints:
- Explanation Style: {style_input}
- Output Length: {length_input}
""",
    input_variables=["user_prompt", "style_input", "length_input"],
    validate_template=True
)

templete.save('templete.json')