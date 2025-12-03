from worldbuilding_bot import WorldbuildingAssistant


def test_worldbuilding_response_sections():
    bot = WorldbuildingAssistant(random_seed=1)
    reply = bot.respond("Design a city among floating islands with storm mages.")
    assert "Location Hook" in reply
    assert "Culture Detail" in reply
    assert "Conflict" in reply
    assert "Sensory Detail" in reply
    assert "Forward Beat" in reply


def test_writer_mode_activation():
    bot = WorldbuildingAssistant(random_seed=2)
    reply = bot.respond("Rewrite this paragraph about a lonely archivist and adjust the tone.")
    assert reply.startswith("✍️ Rewrite:")
    assert "Edits to consider" in reply
    assert "Forward beat" in reply


def test_topics_from_history_are_tracked():
    bot = WorldbuildingAssistant(random_seed=3)
    bot.respond("Tell me about the city of glass towers.")
    reply = bot.respond("Give me more conflict options.")
    assert "glass" in reply or "towers" in reply
