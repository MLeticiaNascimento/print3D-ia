def detect_intent(user_text):

    text = user_text.lower()

    if any(word in text for word in [
        "yes", "yeah", "yup", "indeed", "correct",
        "sim", "isso", "exato", "correto"
    ]):
        return "confirmation"

    elif any(word in text for word in [
        "nozzle", "mesa", "descola", "entup", "temperatura",
        "filamento", "warping", "stringing", "camada", "falha"
    ]):
        return "maintenance"

    elif any(word in text for word in [
        "update", "insert", "add", "new", "model", "file",
        "model for print", "3d model", "create", "criar",
        "modelo", "openscad", "stl"
    ]):
        return "model_help"

    else:
        return "general"