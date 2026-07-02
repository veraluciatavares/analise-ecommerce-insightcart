from sqlalchemy import create_engine

usuario = "postgres"
senha = "5432"
host = "localhost"
porta = "5432"
banco = "ecommerce_olist"

engine = create_engine(
    f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"
)

try:
    with engine.connect() as conn:
        print("Conexão realizada com sucesso!")

except Exception as e:
    print("Erro na conexão:")
    print(e)