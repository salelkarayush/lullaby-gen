import os
import getpass
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableParallel
import streamlit as st

def create_seq_chain():
    load_dotenv()

    if not os.environ.get("GOOGLE_API_KEY"):
        os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter API key for Google Gemini: ")

    llm_model = "gemini-2.5-flash"

    llm = init_chat_model(llm_model, model_provider="google_genai", temperature=0.7)



    lullaby_template = ChatPromptTemplate.from_messages([
        ("system", "You are a caretaker singing lullabies for kids."), 
        ("user", "Write a lullaby about {topic} for students")
    ])


    # lullaby_chain = lullaby_template | llm | StrOutputParser()

    lullaby_chain =  RunnableParallel(
        {
            "language": RunnablePassthrough(),
            "lullaby": lullaby_template | llm | StrOutputParser()
        }
    )
    
    translation_template = ChatPromptTemplate.from_messages([
        ("system", "Translate the following to language specified"), 
        ("user", "translate the following lullaby to {language}: {lullaby}")
    ])

    translation_chain = translation_template | llm | StrOutputParser()

    parallel_chain = RunnableParallel({
        "lullaby": RunnablePassthrough(),
        "translated_lullaby": translation_chain
    })
    
    sequential_chain = lullaby_chain | parallel_chain
    # sequential_chain = RunnablePassthrough.assign(
    #     lullaby=lullaby_chain
    # ).assign(
    #     translated_lullaby=(
    #         lambda x: {
    #             "lullaby": x["lullaby"],
    #             "language": x["language"],
    #         }
    #     )
    #     | translation_chain
    # )
    
    return sequential_chain

def generate_lullaby(topic, language):
    chain = create_seq_chain()

    if not chain:
        print("something wrong with the chain")

    result = chain.invoke({"topic": topic, "language": language})

    # print("Original Lullaby===>")
    # print(result.get("lullaby"))
    # print()
    # print()
    # print("Translated Lullaby===>")
    # print(result.get("translated_lullaby"))
    return result



def main():
    st.set_page_config(page_title="Generate Children's Lullaby",
                       layout="centered")
    st.title("Let AI Write and Translate a Lullaby for You 📖")
    st.header("Get Started...")
    
    topic_input = st.text_input(label="What's the topic of the lullaby?")
    language_input = st.text_input(label="Translate the lullaby into...")

    submit_button = st.button("Submit")
    if topic_input and language_input:
        if submit_button:
            with st.spinner("Generating lullaby..."):
                response = generate_lullaby(topic=topic_input,
                                            language=language_input)
                
                with st.expander("English Version"):
                    st.write(response.get('lullaby')['lullaby'])
                with st.expander(f"{language_input} Version"):
                    st.write(response.get('translated_lullaby'))

            st.success("Lullaby Successfully Generated!")

if __name__ == "__main__":
    main()
