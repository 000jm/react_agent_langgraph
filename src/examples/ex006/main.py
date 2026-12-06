
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langgraph.graph.state import RunnableConfig

from rich import print
from rich.markdown import Markdown
from rich.prompt import Prompt

from examples.ex006.graph import build_graph
from examples.ex006.prompts import SYSTEM_PROMPT


# def main() -> None:
#     config = RunnableConfig(configurable={'thread_id': 1})
#     graph = build_graph()

#     while True:
#         user_input = input('Digite sua mensagem: ')

#         if (user_input.lower()) in ['exit', 'quit', 'q']:
#             break

#         system_message = SystemMessage(
#             'voce e um agente que tem que ser muito bom pra responder de acordo com o que for dado'
#             'faca as melhores decisoes sempre fale na lingua de quem pediu'
#         )
#         human_message = HumanMessage(user_input)
#         current_messages = [system_message, human_message]
#         result = graph.invoke({'messages': current_messages}, config)

#         print(result['messages'][-1].content)

def main() -> None:
    config = RunnableConfig(configurable={'thread_id': 1})
    graph = build_graph()
    all_messages: list[BaseMessage] = []

    prompt = Prompt()
    prompt.prompt_suffix = ""

    while True:
        user_input = prompt.ask("[bold cyan]Você: \n")
        print(Markdown("\n\n --- \n\n"))

        if (user_input.lower()) in ['exit', 'quit', 'q']:
            break

        system_message = SystemMessage(SYSTEM_PROMPT)
        human_message = HumanMessage(user_input)
        current_loop_messages = [human_message]

        if len(all_messages) == 0:
            current_loop_messages = [system_message, human_message]

        result = graph.invoke({'messages': current_loop_messages}, config)

        print("[bold cyan]Resposta: \n")
        print(Markdown(result['messages'][-1].content))
        print(Markdown("\n\n --- \n\n"))

        all_messages = result['messages']

    print(all_messages)

if __name__ == '__main__':
    main()
