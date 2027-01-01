"""Compare the original model with the fine-tuned one on the test set."""

import argparse
import json
from pathlib import Path

from tags import is_valid_tag, score

HERE = Path(__file__).parent
EXAMPLE = "BACKPACK | RED | GYM | MON"
INSTRUCTIONS = (
    "Write a tag with four parts: ITEM | COLOR | PLACE | DAY. Use capital letters and a "
    f"three-letter day. Answer with only the tag, like this: {EXAMPLE}"
)


def load_model(name):
    from transformers import AutoModelForCausalLM, AutoTokenizer

    return AutoModelForCausalLM.from_pretrained(name), AutoTokenizer.from_pretrained(name)


def generate(model, tokenizer, messages) -> str:
    inputs = tokenizer.apply_chat_template(
        messages, add_generation_prompt=True, return_tensors="pt", return_dict=True
    )
    output = model.generate(
        **inputs, max_new_tokens=40, do_sample=False, pad_token_id=tokenizer.eos_token_id
    )
    new_tokens = output[0][inputs["input_ids"].shape[1] :]
    return tokenizer.decode(new_tokens, skip_special_tokens=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="HuggingFaceTB/SmolLM2-135M-Instruct")
    parser.add_argument("--tuned", default=str(HERE / "merged"))
    parser.add_argument("--show", action="store_true", help="print every answer")
    args = parser.parse_args()

    with open(HERE / "data" / "test.jsonl", encoding="utf-8") as file:
        tests = [json.loads(line) for line in file]

    # The original model gets one try with instructions, so that the comparison is fair.
    runs = [
        ("original", args.base, False),
        ("original + instructions", args.base, True),
        ("fine-tuned", args.tuned, False),
    ]
    print(f"{'Model':<25} {'Valid tag':>9} {'Parts right':>12} {'All right':>10}")
    for label, name, use_instructions in runs:
        model, tokenizer = load_model(name)
        valid = parts = perfect = 0
        for test in tests:
            messages = test["prompt"]
            if use_instructions:
                messages = [{"role": "system", "content": INSTRUCTIONS}, *messages]
            answer = generate(model, tokenizer, messages)
            expected = test["completion"][0]["content"]
            if args.show:
                print(f"  {expected:<38} {answer[:60]!r}")
            valid += is_valid_tag(answer)
            parts += score(answer, expected)
            perfect += answer == expected
        n = len(tests)
        print(f"{label:<25} {valid:>6}/{n:<2} {parts:>8}/{4 * n:<3} {perfect:>7}/{n:<2}")


if __name__ == "__main__":
    main()
