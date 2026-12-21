from src.agents.agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain,
)


def run_research_pipeline(topic: str) -> dict:
    state = {}

    # Search agent working
    print("\n" + "=" * 50)
    print("step 1 - search agent is working ...")
    print("=" * 50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]
    })
    state["search_results"] = search_result["messages"][-1].content

    print("\n search result ", state["search_results"])

    # Reader agent working
    print("\n" + "=" * 50)
    print("step 2 - reader agent is working ...")
    print("=" * 50)

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"Based on the following search results, scrape the most relevant URLs "
                f"and extract detailed information:\n\n{state['search_results']}",
            )
        ]
    })
    state["scraped_content"] = reader_result["messages"][-1].content

    print("\n scraped content ", state["scraped_content"])

    # Writer chain working
    print("\n" + "=" * 50)
    print("step 3 - writer is drafting the report ...")
    print("=" * 50)

    research_combined = (
        f"Search Results:\n{state['search_results']}\n\n"
        f"Scraped Content:\n{state['scraped_content']}"
    )
    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined,
    })

    print("\n report ", state["report"])

    # Critic chain working
    print("\n" + "=" * 50)
    print("step 4 - critic is reviewing the report ...")
    print("=" * 50)

    state["critique"] = critic_chain.invoke({
        "report": state["report"],
    })

    print("\n critique ", state["critique"])

    return state