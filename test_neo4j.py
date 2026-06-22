from config import driver

with driver.session() as session:

    result = session.run(
        """
        RETURN 'CONNECTED' as status
        """
    )

    print(result.single()["status"])