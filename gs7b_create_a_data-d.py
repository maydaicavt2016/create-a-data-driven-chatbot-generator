class DataDrivenChatbotGenerator:
    def __init__(self, intent_repository, response_repository, nlu_model):
        """
        :param intent_repository: IntentRepository
        :param response_repository: ResponseRepository
        :param nlu_model: NaturalLanguageUnderstandingModel
        """
        self.intent_repository = intent_repository
        self.response_repository = response_repository
        self.nlu_model = nlu_model

    def generate_chatbot(self, bot_name, bot_description, intents):
        """
        :param bot_name: str
        :param bot_description: str
        :param intents: list of Intent
        :return: Chatbot
        """
        chatbot = Chatbot(bot_name, bot_description)
        for intent in intents:
            chatbot.add_intent(intent)
        return chatbot

class IntentRepository:
    def get_intents(self):
        """
        :return: list of Intent
        """
        pass

class ResponseRepository:
    def get_responses(self, intent):
        """
        :param intent: Intent
        :return: list of Response
        """
        pass

class NaturalLanguageUnderstandingModel:
    def train(self, training_data):
        """
        :param training_data: list of (utterance, intent)
        """
        pass

    def predict(self, utterance):
        """
        :param utterance: str
        :return: Intent
        """
        pass

class Intent:
    def __init__(self, name, description, responses):
        """
        :param name: str
        :param description: str
        :param responses: list of Response
        """
        self.name = name
        self.description = description
        self.responses = responses

class Response:
    def __init__(self, text, is_default=False):
        """
        :param text: str
        :param is_default: bool
        """
        self.text = text
        self.is_default = is_default

class Chatbot:
    def __init__(self, name, description):
        """
        :param name: str
        :param description: str
        """
        self.name = name
        self.description = description
        self.intents = []

    def add_intent(self, intent):
        """
        :param intent: Intent
        """
        self.intents.append(intent)

    def respond(self, utterance):
        """
        :param utterance: str
        :return: str
        """
        intent = self.nlu_model.predict(utterance)
        responses = self.response_repository.get_responses(intent)
        return self._select_response(responses)

    def _select_response(self, responses):
        # implement response selection logic
        pass