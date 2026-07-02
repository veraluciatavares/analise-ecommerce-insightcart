import pandas as pd
from datetime import datetime
from sqlalchemy import create_engine


def extract():

    print("Extraindo dados...")

    return pd.read_csv('../Data/olist_orders_dataset.csv')



def transform(df):

    print("Transformando dados...")

    date_columns = [
        'order_purchase_timestamp',
        'order_approved_at',
        'order_delivered_carrier_date',
        'order_delivered_customer_date',
        'order_estimated_delivery_date'
    ]

    for col in date_columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')

    df = df.drop_duplicates()

    return df



def generate_quality_report(df):

    report = {

        "data_execucao": datetime.now(),
        "total_registros": len(df),
        "total_colunas": len(df.columns),
        "duplicados": df.duplicated().sum()

    }


    print("\n===== RELATÓRIO DE QUALIDADE =====")


    for chave, valor in report.items():

        print(f"{chave}: {valor}")


    print("\nValores nulos por coluna:")

    print(df.isnull().sum())



def load(df):

    print("\nCarregando dados no PostgreSQL...")


    engine = create_engine(
        "postgresql://postgres:5432@localhost:5432/postgres"
    )


    df.to_sql(

        "orders",

        engine,

        if_exists="replace",

        index=False

    )


    print("Dados carregados com sucesso!")



def main():

    orders = extract()


    print(f"Registros lidos: {len(orders)}")


    orders = transform(orders)


    print(f"Registros após tratamento: {len(orders)}")


    generate_quality_report(orders)


    load(orders)


    print("\nPipeline concluído com sucesso!")



if __name__ == "__main__":

    main()
