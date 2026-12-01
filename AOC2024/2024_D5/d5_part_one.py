with open('puzzle_input.txt', 'r') as file:
    content = file.read()

sections = content.strip().split('\n\n')

restrictions = sections[0].splitlines()
printing_instructions = sections[1].splitlines()

# Print the lists to verify
print("Restrictions: ", restrictions)
print("Instructions:", printing_instructions)

def parse_restrictions(restrictions):
    parsed_restrictions = {}
    for restriction in restrictions:
        restriction = restriction.split('|')
        if restriction[1] in parsed_restrictions:
            parsed_restrictions[restriction[1]].append(restriction[0])
        else:
            parsed_restrictions[restriction[1]] = [restriction[0]]
    return parsed_restrictions


def check_printing_instruction(print_restrictions, print_instructions):
    correct_instructions = []
    for instruction in print_instructions:
        seen_pages = []
        correct_instruction = True
        instruction = instruction.split(',')
        print(instruction)
        for page in instruction:
            if not correct_instruction:
                break
            if page in print_restrictions:
                print(f'restriction found: {page} for restriction {print_restrictions[page]} and seen pages {seen_pages}')
                if not correct_instruction:
                    break
                for page_restriction in print_restrictions[page]:
                    if page_restriction not in seen_pages:
                        correct_instruction = False
                        break
            seen_pages.append(page)
        if correct_instruction:
            correct_instructions.append(instruction)
    return correct_instructions

restrictions = parse_restrictions(restrictions)
print(restrictions)
print(check_printing_instruction(restrictions, printing_instructions))
