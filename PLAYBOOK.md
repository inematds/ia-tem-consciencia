# Reconstrua o conferidor em uma pasta vazia

Você vai montar um programa local que orienta a leitura de alegações sobre consciência em IA. O fluxo é trecho e categoria → perguntas → conferência humana. Use Git e Python 3.9 ou mais recente. O programa usa a biblioteca padrão e roda sem conexão depois de obter os arquivos.

- conferir.py guarda as perguntas, explica a categoria de evidência e lê a entrada.
- exemplos/ tem três registros inventados.
- test_conferir.py confere o texto emitido e a validação.
- docs/debate.md guarda datas, links e definições.

## Como montar a lógica

Comece com a tabela de indicadores do relatório que o guia cita. Escreva uma tupla com o código e uma pergunta concreta para cada propriedade. A função deve marcar como “A verificar” cada propriedade porque o trecho, sozinho, não traz medições. Mantenha a categoria da evidência como escolha explícita de quem analisa.

Crie um dicionário que associe relato, comportamento e mecanismo a duas frases: o que esse tipo de material pode sustentar e qual checagem fazer a seguir. Para a função conferir, valide que o trecho tem conteúdo, selecione as duas frases e percorra a tabela de indicadores sem inferir estados mentais. Use argparse para receber uma opção de tipo e um arquivo ou stdin. A [implementação](conferir.py) mostra cada um desses blocos.

## Monte e teste com os arquivos completos

1. 🧠 Crie a pasta e copie os arquivos. Substitua /caminho/ia-tem-consciencia pelo caminho absoluto da sua cópia do repositório.

       mkdir -p bancada-consciencia
       cd bancada-consciencia
       origem=/caminho/ia-tem-consciencia
       cp "$origem/conferir.py" "$origem/test_conferir.py" .
       cp -R "$origem/exemplos" "$origem/docs" .
       ls conferir.py test_conferir.py exemplos docs

   A última linha lista os dois scripts e o conteúdo das duas pastas.

2. ⚙️ Conheça o [conferidor](conferir.py). Cada par da tabela INDICADORES tem o código original e uma pergunta em português. LEITURAS liga cada categoria a uma ação de checagem. Execute:

       python3 -B conferir.py --arquivo exemplos/relato.txt
       python3 -B conferir.py --tipo comportamento --arquivo exemplos/comportamento.txt
       python3 -B conferir.py --tipo mecanismo --arquivo exemplos/mecanismo.txt

   Cada relatório apresenta a categoria, a próxima checagem e as perguntas marcadas como “A verificar”.

3. ⚙️ Rode python3 -B -m unittest -v. Confira que a última linha é OK.

## Execução e acompanhamento

Rode quando quiser revisar uma alegação. O programa escreve a ficha no terminal. Para registrar a sua análise, anote sua resposta a cada pergunta pertinente e a evidência que usou.

## Se o comando falhar

Confira o caminho e a codificação UTF-8. Se a entrada estiver vazia, acrescente a afirmação ou escolha um dos exemplos. Para comparar outro cenário, mantenha o registro fictício separado e execute a suíte depois de editar as perguntas.
