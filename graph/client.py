from neo4j import AsyncGraphDatabase
from apps.api.config import get_settings

settings = get_settings()

class GraphClient:
    def __init__(self):
        self.driver = AsyncGraphDatabase.driver(
            settings.neo4j_uri,
            auth=(settings.neo4j_user, settings.neo4j_password),
        )

    async def close(self):
        await self.driver.close()

    async def find_cards_for_merchant(self, merchant: str):
        async with self.driver.session() as session:
            result = await session.run(
                "MATCH (c:Card)-[:ACCELERATES_ON]->(m:Merchant {name: $merchant}) RETURN c",
                merchant=merchant,
            )
            return [record["c"] async for record in result]

    async def find_transfer_partners(self, card_name: str):
        async with self.driver.session() as session:
            result = await session.run(
                "MATCH (c:Card {name: $card})-[:TRANSFERS_TO]->(t:TravelPartner) RETURN t",
                card=card_name,
            )
            return [record["t"] async for record in result]
