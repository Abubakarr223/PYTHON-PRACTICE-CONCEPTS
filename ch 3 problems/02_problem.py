letter = '''
            Dear <|Name|>,
            You are selected!
            <|Date|>
            '''

print(letter.replace("<|Name|>", "Ashraf").replace("<|Date|>", "9 June"))