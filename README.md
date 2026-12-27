# IA tem consciência?

[![IA tem consciência?](guia/assets/banner.jpg)](https://inematds.github.io/ia-tem-consciencia/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[Guia de uso](https://inematds.github.io/ia-tem-consciencia/guia/) · [Construir do zero](PLAYBOOK.md)

## O que é

Você vê um chat dizer que sente saudade e quer saber o que isso demonstra. Este kit gratuito ajuda a avaliar alegações sobre consciência em IA. Use o método Perguntas de Evidência para distinguir o que a IA escreveu, o que fez num teste e o que se observou do seu funcionamento interno. O guia pode ser lido no navegador, e o conferidor roda localmente com Python.

## Peça para a sua IA

> Leia o repositório, explique como distinguir fala, comportamento e mecanismo e rode os exemplos fictícios com a minha autorização. Mostre que conclusão a evidência permite e o que eu ainda precisaria verificar.

## Quanto custa

O guia e o kit são gratuitos, e o conferidor roda no seu computador sem cobrança por uso. A IA é opcional: se você colar o pedido pronto na sua, o uso conta no limite do plano que você já tem. Se for assinar um, confira o preço no site oficial.

- **🧠 IA:** Opcional. Lê o kit, mostra como rodar o exemplo e ajuda a separar fala, comportamento e mecanismo. O uso conta no limite do seu plano.
- **⚙️ Programa, sem IA:** O conferidor em Python lê o trecho e mostra 14 perguntas e a próxima checagem. Os testes também rodam no computador, sem gastar IA.

## O que vem no kit

Este kit serve para você avaliar uma alegação de que a IA tem consciência. Para isso, você recebe:

- Conferidor local com perguntas baseadas em 14 propriedades propostas na literatura e uma próxima checagem para cada tipo de evidência.
- Três exemplos fictícios para comparar um autorrelato, um ensaio comportamental e um estudo de mecanismo.
- [Linha do tempo e glossário](docs/debate.md) para localizar as pesquisas e entender os termos.
- [Playbook](PLAYBOOK.md) para montar um exemplo funcional e testes para repetir a verificação.

## Três visões

- Roadmap — trilha de avaliação no [guia](https://inematds.github.io/ia-tem-consciencia/guia/).
- Playbook — [montagem e verificação do zero](PLAYBOOK.md).
- Kit — conferidor, documentação, exemplos e testes deste repositório.

## Instalação técnica

Em um computador com Git e Python 3.9 ou mais recente:

    git clone https://github.com/inematds/ia-tem-consciencia.git
    cd ia-tem-consciencia
    python3 -B -m unittest -v
    python3 -B conferir.py --arquivo exemplos/relato.txt

O programa lê arquivo UTF-8 ou entrada padrão com --stdin. O padrão é --tipo relato. Escolha comportamento para resultados de um ensaio ou mecanismo para um estudo das operações internas. Para um material que misture os três, execute a ficha separadamente para cada evidência. O [glossário da ficha](docs/debate.md#termos-da-ficha) explica termos como processamento recorrente e codificação preditiva. A ferramenta valida que o trecho contém texto e usa a categoria que você escolheu. O resultado é um roteiro para leitura humana.

O script usa a biblioteca padrão, mantém o trecho em memória e imprime a orientação. Uma entrada vazia, arquivo inválido ou opção desconhecida gera saída 2. No Windows, use py -3 no lugar de python3. Você pode experimentar o método só com os exemplos do guia.

## O processo, do início ao fim

1. 🧠 Você escolhe a alegação e guarda o contexto. Para praticar, abra [o exemplo fictício](exemplos/relato.txt).
2. ⚙️ O programa mostra a ficha. Rode python3 -B conferir.py --arquivo exemplos/relato.txt e procure “O que pode sustentar” e “Próxima checagem”.
3. 🧠 Compare outra categoria. Rode python3 -B conferir.py --tipo mecanismo --arquivo exemplos/mecanismo.txt e veja quais dados teria de pedir ao autor do suposto estudo.
4. 🧠 Consulte [a linha do tempo](docs/debate.md) e registre, ao lado de cada indicador pertinente, o material que poderia sustentá-lo.
5. ⚙️ Para verificar a instalação, rode python3 -B -m unittest -v. A suíte verifica a lista de indicadores, os três encaminhamentos, a saída sem o texto original e a rejeição de entrada vazia.

## Base científica

O roteiro coloca as propriedades propostas por [Butlin e colegas (2023), §2.6](https://arxiv.org/html/2308.08708v3) em forma de pergunta. Cada propriedade depende de uma teoria e da qualidade das evidências. O texto do chat pode documentar o que foi escrito naquele contexto. A existência de experiência subjetiva segue em aberto.
