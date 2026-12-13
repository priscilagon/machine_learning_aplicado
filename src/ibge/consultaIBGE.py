# Importa a biblioteca 'requests' para fazer requisições HTTP à API do IBGE
import requests
# Importa a biblioteca nativa 'unicodedata' para tratar caracteres especiais e acentuação
import unicodedata


# Função auxiliar para padronizar textos (remove acentos e converte para minúsculas)
def remover_acentos(texto):
    # Decompõe os caracteres acentuados em caractere base + acento separado (forma NFD)
    # Exemplo: "á" passa a ser "a" + "´"
    texto_normalizado = unicodedata.normalize("NFD", texto)
    
    # Reconstrói a string mantendo apenas os caracteres que NÃO são marcas de acento ("Mn" = Nonspacing Mark)
    # Ao final, converte tudo para letras minúsculas com .lower() para facilitar a comparação
    return "".join(
        caractere
        for caractere in texto_normalizado
        if unicodedata.category(caractere) != "Mn"
    ).lower()


# Solicita os dados de entrada ao usuário e remove espaços extras nas pontas com .strip()
nome_cidade = input("Digite o nome da cidade: ").strip()
# Converte a sigla do estado para letras maiúsculas com .upper() (ex.: "am" vira "AM")
uf = input("Digite a sigla do estado: ").strip().upper()

# Valida se a sigla do estado (UF) possui exatamente 2 caracteres antes de consultar a API
if len(uf) != 2:
    print("A UF deve possuir duas letras. Por exemplo: RS, SP ou MG")
else:
    # Monta a URL dinâmica do endpoint de municípios por estado da API de Localidades do IBGE
    url = f"https://servicodados.ibge.gov.br/api/v1/localidades/estados/{uf}/municipios"
    
    # Bloco try/except para capturar falhas de rede, timeout ou erros HTTP sem quebrar o programa
    try:
        # Envia a requisição GET para a API com limite de espera (timeout) de 15 segundos
        resposta = requests.get(url, timeout=15)
        
        # Verifica se a resposta teve sucesso (código HTTP 200); caso contrário, dispara uma exceção
        resposta.raise_for_status()
        
        # Converte o corpo da resposta (formato JSON) em uma lista de dicionários Python
        municipios = resposta.json()
        
        # Inicializa a variável de controle como None (vazia) antes de iniciar a busca
        cidade_encontrada = None
        
        # Percorre cada dicionário de município retornado pela API para o estado informado
        for municipio in municipios:
            # Compara o nome vindo da API com o digitado pelo usuário, ambos sem acento e em minúsculas
            if remover_acentos(municipio["nome"]) == remover_acentos(nome_cidade):
                # Armazena o dicionário completo do município encontrado
                cidade_encontrada = municipio
                # Interrompe o laço 'for' imediatamente, pois a cidade já foi localizada
                break
        
        # Após o término do laço, verifica se alguma cidade foi encontrada
        if cidade_encontrada:
            print("--------- DADOS DO MUNICÍPIO ------------")
            print("Município:", cidade_encontrada["nome"])
            print("Sigla UF:", uf)
            print("Código IBGE:", cidade_encontrada["id"])
            
            # Acessa de forma segura (.get) o sub-dicionário da região imediata
            regiao_imediata = cidade_encontrada.get("regiao-imediata")
            
            if regiao_imediata:
                print("Região imediata:", regiao_imediata["nome"])
                
                # Dentro de 'regiao-imediata', acessa os dados da região intermediária
                regiao_intermediaria = regiao_imediata.get("regiao-intermediaria")
                
                if regiao_intermediaria:
                    print("Região intermediária:", regiao_intermediaria["nome"])
                    
                    # Dentro de 'regiao-intermediaria', acessa os dados completos do estado (UF)
                    estado = regiao_intermediaria.get("UF")
                    
                    if estado:
                        print("Estado:", estado["nome"])
                        # Acessa o dicionário interno 'regiao' dentro de 'UF' para obter a macrorregião (ex.: Norte)
                        print("Região do Brasil:", estado["regiao"]["nome"])
        else:
            # Exibido apenas se o laço percorrer todos os municípios do estado e não encontrar correspondência
            print("Cidade não encontrada")
            
    # Captura qualquer erro relacionado à biblioteca requests (sem internet, URL inválida, erro 404/500, etc.)
    except requests.exceptions.RequestException as erro:
        print("Erro ao consultar a API do IBGE:", erro)