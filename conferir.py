"""Roteiro local de leitura de evidências sobre consciência em IA."""

import argparse
import sys
from pathlib import Path

INDICADORES = (
    ("RPT-1", "Os módulos de entrada reutilizam estados anteriores no próprio processamento?"),
    ("RPT-2", "A percepção integra entradas em representações organizadas?"),
    ("GWT-1", "Há módulos especializados que podem operar em paralelo?"),
    ("GWT-2", "Um espaço de capacidade limitada seleciona informação entre os módulos?"),
    ("GWT-3", "A informação selecionada fica disponível para todos os módulos?"),
    ("GWT-4", "O estado do espaço de trabalho permite consultar módulos em sequência?"),
    ("HOT-1", "A percepção usa processos generativos, influências de cima para baixo ou sinais ruidosos?"),
    ("HOT-2", "Um monitor interno distingue representações perceptivas confiáveis de ruído?"),
    ("HOT-3", "O sistema usa esse monitoramento para atualizar crenças e orientar ações?"),
    ("HOT-4", "Uma codificação esparsa e suave representa qualidades perceptivas?"),
    ("AST-1", "O sistema representa e prevê o próprio estado de atenção para controlá-lo?"),
    ("PP-1", "Os módulos de entrada usam codificação preditiva?"),
    ("AE-1", "O sistema aprende com retorno e escolhe ações flexivelmente diante de metas concorrentes?"),
    ("AE-2", "O sistema modela efeitos das próprias ações sobre entradas e usa isso para perceber ou agir?"),
)

LEITURAS = {
    "relato": (
        "Se o trecho é autêntico e completo, ele documenta as palavras emitidas naquele contexto.",
        "Confira a conversa completa e se a pergunta pedia que a IA interpretasse um personagem.",
    ),
    "comportamento": (
        "Um ensaio registrado pode documentar comportamento nas condições examinadas.",
        "Peça versão do sistema, condições de comparação, repetições e resultados completos.",
    ),
    "mecanismo": (
        "Um estudo interno pode sustentar propriedades específicas do sistema que examinou.",
        "Peça uma descrição técnica, o método de intervenção e o vínculo com cada indicador.",
    ),
}


def conferir(trecho, tipo):
    if not trecho.strip():
        raise ValueError("Forneça uma afirmação ou trecho com texto.")
    alcance, proximo = LEITURAS[tipo]
    perguntas = "\n".join(
        f"{codigo} | A verificar | {pergunta}" for codigo, pergunta in INDICADORES
    )
    return (
        f"Tipo de evidência escolhido: {tipo}\n"
        f"O que pode sustentar: {alcance}\n"
        f"Próxima checagem: {proximo}\n\n"
        f"Indicadores de Butlin et al. (2023), https://arxiv.org/abs/2308.08708\n"
        f"{perguntas}\n\n"
        "O trecho sozinho não estabelece experiência subjetiva nem sua ausência.\n"
        "Use a lista para anotar evidências, sem somar pontos."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    entrada = parser.add_mutually_exclusive_group(required=True)
    entrada.add_argument("--arquivo", type=Path, help="Arquivo UTF-8 com a alegação ou conversa")
    entrada.add_argument("--stdin", action="store_true", help="Ler um trecho pela entrada padrão")
    parser.add_argument("--tipo", choices=LEITURAS, default="relato")
    args = parser.parse_args()
    try:
        trecho = sys.stdin.read() if args.stdin else args.arquivo.read_text(encoding="utf-8-sig")
        print(conferir(trecho, args.tipo))
    except (OSError, ValueError) as erro:
        parser.exit(2, f"Erro: {erro}\n")


if __name__ == "__main__":
    main()
