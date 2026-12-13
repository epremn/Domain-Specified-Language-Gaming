from lark.exceptions import LarkError
from lark import Lark, Transformer

grammar_rules = """
start: statement+
statement: entity_def | move_action | event_stmt
entity_def: "ENTITY" IDENTIFIER "AT" "("NUMBER "," NUMBER")" "{" entity_body* "}"
entity_body: "HP" "=" NUMBER     -> set_hp
           | "SPEED" "=" NUMBER   -> set_speed
           | "SPRITE" "=" STRING  -> set_sprite
move_action: "MOVE" IDENTIFIER DIRECTION NUMBER

event_stmt: "ON" EVENT_TYPE "DO" statement+ "END"

DIRECTION: "UP" | "DOWN" | "LEFT"| "RIGHT"
EVENT_TYPE: "COLLISION" | "KEY_PRESS" | "START"

IDENTIFIER: /[a-zA-Z_][a-zA-Z0-9_]*/
NUMBER: /[0-9]+/
STRING: /"[^"\\\\]*(?:\\\\.[^"\\\\]*)*"/

%import common.WS
%ignore WS
"""

class GameASTTransformer(Transformer):
    def statement(self, children):
        return children[0]  # Unpacks the statement tree into the raw tuple

    def set_hp(self, tokens):
        return ("HP", int(tokens[0]))

    def set_speed(self, tokens):
        return ("SPEED", int(tokens[0]))

    def set_sprite(self, tokens):
        return ("SPRITE", str(tokens[0]).strip('"\''))

    def entity_def(self, children):
        entity_name = str(children[0])
        pos_x = int(children[1])
        pos_y = int(children[2])
        properties_dict = dict(children[3:])
        return ("SPAWN_ENTITY", entity_name, pos_x, pos_y, properties_dict)

    def move_action(self, children):
        entity_name = str(children[0])
        direction = str(children[1])
        amount = int(children[2])
        return ("MOVE", entity_name, direction, amount)

    def event_stmt(self, children):
        event_name = str(children[0])
        actions_list = list(children[1:])
        return ("ON_EVENT", event_name, actions_list)

    def start(self, children):
        return list(children)


PARSER_INSTANCE = Lark(
    grammar=grammar_rules,
    parser="lalr",
    transformer=GameASTTransformer()
)

def parse_game_code(source_code_text):
    try:
        ast_result = PARSER_INSTANCE.parse(source_code_text)
        return ("SUCCESS", ast_result)
    except LarkError as err:
        return ("ERROR", str(err))  # Fixed from err.Message to str(err)