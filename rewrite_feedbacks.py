# -*- coding: utf-8 -*-
import json
from pathlib import Path

areas = {
    "vida-espiritual": {
        "nome": "Vida Espiritual & Propósito Pessoal",
        "needs": {
            "certainty": {
                "pain": "Você até ama a Deus, mas não sustenta rotina básica de oração e palavra. Cada semana vira improviso e a fé oscila com o humor.",
                "risk": "Se continuar assim, o coração perde direção, a família deixa de olhar para você como referência e qualquer crise vira terremoto espiritual.",
                "escapes": [
                    "Maratonar cultos on-line sem praticar nada no dia a dia",
                    "Usar trabalho e tarefas da igreja para evitar silêncio com Deus",
                    "Buscar profecias de terceiros em vez de assumir devocional pessoal"
                ]
            },
            "variety": {
                "pain": "Os encontros com Deus ficaram previsíveis: mesma música, mesma oração, mesma leitura corrida.",
                "risk": "Com o tempo, você começa a achar a vida espiritual chata e procura emoção em lugares que esvaziam a alma.",
                "escapes": [
                    "Pular de igreja em igreja atrás de novidade",
                    "Consumir vídeos motivacionais no lugar da presença real",
                    "Brincar com doutrinas estranhas só para sentir emoção"
                ]
            },
            "significance": {
                "pain": "Você serve, mas sente que ninguém vê. Parece que sua fé não muda nada na comunidade.",
                "risk": "Essa sensação rouba identidade, nasce inveja dos outros ministérios e você considera abandonar o chamado.",
                "escapes": [
                    "Montar um personagem espiritual nas redes",
                    "Disputar microfone e cargos",
                    "Ficar em casa reclamando que ninguém reconhece"
                ]
            },
            "connection": {
                "pain": "Os relacionamentos na igreja estão superficiais. Você lidera, mas não abre o coração para ninguém.",
                "risk": "Sem cobertura, qualquer tentação derruba e a família percebe o distanciamento.",
                "escapes": [
                    "Participar só de transmissões e evitar célula presencial",
                    "Fingir que está tudo bem para não pedir ajuda",
                    "Criar panelinhas familiares dentro da igreja"
                ]
            },
            "growth": {
                "pain": "Estudo bíblico virou repetição de versículos soltos. Não há mentor acompanhando a sua jornada.",
                "risk": "Você começa a ensinar frases prontas, perde profundidade e fica vulnerável a qualquer doutrina.",
                "escapes": [
                    "Comprar cursos e nunca terminar",
                    "Usar frases de efeito no lugar de reflexão",
                    "Criticar quem estuda mais para não admitir a estagnação"
                ]
            },
            "contribution": {
                "pain": "Você diz sim pra tudo, se esgota e não lidera ninguém para assumir com você.",
                "risk": "Vem burnout ministerial, ressentimento com a igreja e a casa paga a conta.",
                "escapes": [
                    "Fazer tudo sozinho para manter controle",
                    "Aceitar convites por culpa e não por direção",
                    "Ficar só em oração e nunca ir ao campo"
                ]
            }
        }
    },
