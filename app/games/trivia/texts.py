"""Lo que el concurso le escribe a la gente, en los dos idiomas.

El cuestionario lo escribe el modelo y sale en el idioma que se le pida (ver
:mod:`app.games.trivia.questions`); esto es el marco: anuncios, avisos,
respuestas correctas y clasificación.
"""

from __future__ import annotations

from app.i18n import Catalogue

TEXTS: Catalogue = {
    "es": {
        "topic.default": "cultura general",
        "announce": (
            "🧠 *CONCURSO DE PREGUNTAS*\n\n"
            "Tema: *{topic}*\n"
            "{questions} preguntas · {options} opciones · {seconds:g} segundos cada una"
        ),
        "no_questions": (
            "😕 No he podido preparar las preguntas. Volvé a intentarlo, o "
            "pedime otro tema."
        ),
        "fallback_bank": (
            "⚠️ No pude generar preguntas del tema pedido, así que van "
            "preguntas de cultura general del repertorio de siempre."
        ),
        "llm_failed.auth": (
            "🔑 El proveedor del modelo rechazó la clave al escribir las preguntas. "
            "Revisá {variable} y recreá el servicio."
        ),
        "llm_failed.quota": (
            "📉 El modelo rechazó la petición por cuota al escribir las preguntas "
            "({variable}). Esperá un rato o revisá el plan."
        ),
        "llm_failed.timeout": "⏱️ El modelo tardó demasiado en escribir las preguntas.",
        "llm_failed.error": (
            "⚠️ Falló la llamada al modelo al escribir las preguntas. El detalle "
            "está en el log, en llm.invoke_failed."
        ),
        "llm_failed.unusable": (
            "⚠️ El modelo respondió, pero ninguna pregunta era publicable. Probá "
            "con otro tema."
        ),
        "poll_failed": "⚠️ No pude publicar la pregunta {number}. Sigo con la siguiente.",
        "unlocked_after_silence": (
            "🔊 Nadie pudo responder la primera pregunta, así que reabro el chat "
            "por si el silencio lo estaba impidiendo. Seguimos."
        ),
        "answers.header": "📖 *RESPUESTAS CORRECTAS*",
        "answers.continued": "📖 *(sigue)*",
        "ranking.empty": "🏁 *RESULTADOS*\n\nNo respondió nadie. Otra vez será.",
        "ranking.header": "🏆 *CLASIFICACIÓN*",
        "ranking.row": "{mark} {name} — {hits}/{total}",
        "ranking.winner": "\n👑 Gana {name}.",
        "ranking.tie": "\n👑 Empate en lo más alto: {names}.",
        "cancelled": "🛑 *Concurso cancelado por el máster.* El chat queda abierto.",
        "summary": "{questions} preguntas, {players} participantes.",
        "summary.winner": " Ganó {name}.",
        "summary.no_hits": " Sin aciertos.",
    },
    "en": {
        "topic.default": "general knowledge",
        "announce": (
            "🧠 *QUIZ*\n\n"
            "Topic: *{topic}*\n"
            "{questions} questions · {options} options · {seconds:g} seconds each"
        ),
        "no_questions": (
            "😕 I could not put the questions together. Try again, or ask me for "
            "another topic."
        ),
        "fallback_bank": (
            "⚠️ I could not generate questions on the topic you asked for, so here "
            "come general knowledge ones from the usual set."
        ),
        "llm_failed.auth": (
            "🔑 The model provider rejected the key while writing the questions. "
            "Check {variable} and recreate the service."
        ),
        "llm_failed.quota": (
            "📉 The model turned the request down over quota while writing the "
            "questions ({variable}). Wait a while or check the plan."
        ),
        "llm_failed.timeout": "⏱️ The model took too long to write the questions.",
        "llm_failed.error": (
            "⚠️ The call to the model failed while writing the questions. The "
            "detail is in the log, under llm.invoke_failed."
        ),
        "llm_failed.unusable": (
            "⚠️ The model answered, but no question was fit to publish. Try "
            "another topic."
        ),
        "poll_failed": "⚠️ I could not publish question {number}. Moving on to the next.",
        "unlocked_after_silence": (
            "🔊 Nobody could answer the first question, so I am reopening the chat "
            "in case the silence was getting in the way. Carrying on."
        ),
        "answers.header": "📖 *CORRECT ANSWERS*",
        "answers.continued": "📖 *(continued)*",
        "ranking.empty": "🏁 *RESULTS*\n\nNobody answered. Next time.",
        "ranking.header": "🏆 *LEADERBOARD*",
        "ranking.row": "{mark} {name} — {hits}/{total}",
        "ranking.winner": "\n👑 {name} wins.",
        "ranking.tie": "\n👑 A tie at the top: {names}.",
        "cancelled": "🛑 *Quiz cancelled by the master.* The chat stays open.",
        "summary": "{questions} questions, {players} players.",
        "summary.winner": " {name} won.",
        "summary.no_hits": " No correct answers.",
    },
}
