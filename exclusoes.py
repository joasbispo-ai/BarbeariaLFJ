"""

MÓDULO DE EXCLUSÃO DE AGENDAMENTOS (OPERAÇÃO DELETE DO CRUD) - BARBEARIA LFJ

RESUMO DE COMO ESTE ARQUIVO FUNCIONA:

1. Localização e Conferência do Registro:
   - O código pede um ID numérico válido (`ler_id_valido`) e busca o registro
     correspondente na tabela `agendamentos` do banco `barbearia_lfj`.
   - Se o ID não existir, informa ao usuário e encerra sem apagar nada.
   - Se existir, exibe os dados do agendamento na tela para que o barbeiro
     confirme qual atendimento está prestes a remover.

2. Confirmação Explícita Antes de Apagar (Segurança Operacional):
   - A exclusão no banco é permanente. Por isso, o sistema exige que o
     usuário digite `S` (maiúsculo ou minúsculo) para confirmar.
   - Qualquer outra resposta cancela a operação com segurança, preservando o
     registro intacto no MySQL Workbench.

3. Cláusula `WHERE id = %s` e `conn.commit()`:
   - O `WHERE id = %s` garante que apenas o registro selecionado seja excluído.
   - O uso de `%s` protege contra SQL Injection, e o `conn.commit()` efetiva
     a remoção no banco de dados.

4. Tratamento de Erros e Encerramento Seguro:
   - O bloco `try / except / finally` captura falhas do MySQL e fecha o cursor
     e a conexão ao final da execução.

"""

from mysql.connector import Error
from conexao import conectar

def excluir_agendamento():
    print("\n--- EXCLUIR AGENDAMENTO ---")

    while True:
        entrada = input("Informe o ID do agendamento que deseja excluir (ou 0 para voltar): ").strip()

        if entrada == "0":
            print("Voltando ao menu principal...")
            return

        if entrada.isdigit() and int(entrada) > 0:
            id_agendamento = int(entrada)
            break

        print("Erro: Informe um ID numérico válido ou 0 para voltar.")

    conn = conectar()
    if not conn:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM agendamentos WHERE id = %s", (id_agendamento,))
        registro = cursor.fetchone()

        if not registro:
            print(f"Nenhum agendamento encontrado com o ID {id_agendamento}.")
            return

        print(f"\nAgendamento localizado: {registro['cliente_nome']} | {registro['servico']} | {registro['data_horario']}")
        confirmacao = input("Tem certeza que deseja excluir este registro? (Sim/Não): ").strip().upper()

        if confirmacao == ["S","sim","Sim","SIM"]:
            cursor.execute("DELETE FROM agendamentos WHERE id = %s", (id_agendamento,))
            conn.commit()
            print("Agendamento excluído permanentemente.")
        else:
            print("Operação cancelada pelo usuário.")
    except Error as erro:
        print(f"\nErro ao excluir registro: {erro}")
    finally:
        if "cursor" in locals():
            cursor.close()
        conn.close()