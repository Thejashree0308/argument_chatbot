from argument_analyzer import analyze_argument


def to_markdown_cell(text: str) -> str:
    text = text.replace("\n", " ")
    text = text.replace("|", "\\|")
    return text


def build_arguments() -> list[str]:
    topics = [
        "social media",
        "phones in class",
        "video games",
        "online exams",
        "remote work",
        "AI tools",
        "school uniforms",
        "curfews",
        "climate policies",
        "fast food",
    ]

    extremes = [
        "everyone always abuses {}",
        "all teenagers are ruined by {}",
        "nobody can use {} responsibly",
        "{} completely destroys productivity",
    ]

    causes = [
        "After {} became common, grades dropped, so {} is the main reason.",
        "We started using {}, and then problems increased, so {} clearly caused them.",
        "Once {} was allowed, everything went wrong, so {} must be to blame.",
    ]

    slopes = [
        "If we allow {}, soon society will collapse.",
        "If we accept {}, next we will accept worse things and end up in chaos.",
        "If we keep expanding {}, it will eventually destroy our freedoms.",
    ]

    adhoms = [
        "Only an idiot would support {}.",
        "Anyone who likes {} is stupid.",
        "We can ignore supporters of {} because they are terrible people.",
    ]

    strawmen = [
        "They say they want {} for safety, but they just want total control.",
        "People who defend {} really just hate freedom.",
        "They claim {} helps education, but they only want to make students suffer.",
    ]

    circular = [
        "{} is bad because {} is bad.",
        "This rule about {} is unfair because it is not fair.",
        "{} works because {} is effective.",
    ]

    emotional = [
        "{} is a disgusting and evil idea, so it must be wrong.",
        "Only a heartless monster would oppose {}.",
        "The thought of {} is so terrible that we must ban it.",
    ]

    balanced = [
        "{} can be harmful when overused, because it may reduce focus and increase stress. Instead of banning it entirely, we should set clear limits and educate people about responsible use.",
        "Although {} has risks, it also offers important benefits, so we should regulate the worst uses rather than forbidding it completely.",
    ]

    args: list[str] = []

    for topic in topics:
        for pattern in extremes:
            args.append(pattern.format(topic))
        for pattern in causes:
            args.append(pattern.format(topic, topic))
        for pattern in slopes:
            args.append(pattern.format(topic))
        for pattern in adhoms:
            args.append(pattern.format(topic))
        for pattern in strawmen:
            args.append(pattern.format(topic))
        for pattern in circular:
            args.append(pattern.format(topic, topic))
        for pattern in emotional:
            args.append(pattern.format(topic))
        for pattern in balanced:
            args.append(pattern.format(topic))

    return args


def main() -> None:
    arguments = build_arguments()
    print("| original_argument | weaknesses | fallacies | improved_argument |")
    print("| --- | --- | --- | --- |")
    for arg in arguments:
        result = analyze_argument(arg)
        weaknesses = "; ".join(result["weaknesses"]) if result["weaknesses"] else ""
        fallacies = "; ".join(result["fallacies"]) if result["fallacies"] else ""
        row = "| {} | {} | {} | {} |".format(
            to_markdown_cell(arg),
            to_markdown_cell(weaknesses),
            to_markdown_cell(fallacies),
            to_markdown_cell(result["improved_argument"]),
        )
        print(row)


if __name__ == "__main__":
    main()
