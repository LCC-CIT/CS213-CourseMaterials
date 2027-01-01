"""Fine-tune a small model with LoRA, then merge the adapter into the model."""

import argparse
from pathlib import Path

import torch
from datasets import load_dataset
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import SFTConfig, SFTTrainer

HERE = Path(__file__).parent
BASE_MODEL = "HuggingFaceTB/SmolLM2-135M-Instruct"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default=BASE_MODEL, help="a Hugging Face name, or a folder")
    parser.add_argument("--epochs", type=float, default=2)
    parser.add_argument("--max-steps", type=int, default=-1, help="stop early, for a quick test")
    args = parser.parse_args(argv)

    data = load_dataset(
        "json",
        data_files={
            "train": str(HERE / "data" / "train.jsonl"),
            "valid": str(HERE / "data" / "valid.jsonl"),
        },
    )
    tokenizer = AutoTokenizer.from_pretrained(args.base)
    model = AutoModelForCausalLM.from_pretrained(args.base, dtype=torch.float32)

    trainer = SFTTrainer(
        model=model,
        processing_class=tokenizer,
        train_dataset=data["train"],
        eval_dataset=data["valid"],
        # LoRA: freeze the model, and train two small matrices beside each of these layers.
        peft_config=LoraConfig(
            r=16,
            lora_alpha=32,
            target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
            task_type="CAUSAL_LM",
        ),
        args=SFTConfig(
            output_dir=str(HERE / "adapter"),
            num_train_epochs=args.epochs,
            max_steps=args.max_steps,
            per_device_train_batch_size=8,
            learning_rate=1e-3,  # high, because the model and the adapters are small
            max_length=256,
            eval_strategy="epoch",
            logging_steps=10,
            save_strategy="no",
            report_to="none",
            bf16=torch.cuda.is_available(),  # 16-bit math is faster, but it needs a GPU
            seed=0,
        ),
    )
    trainer.model.print_trainable_parameters()
    trainer.train()

    # Add the adapter's changes to the original weights, so it's one ordinary model again.
    merged = trainer.model.merge_and_unload()
    merged.save_pretrained(HERE / "merged")
    tokenizer.save_pretrained(HERE / "merged")
    print("Saved the fine-tuned model in the merged folder.")


if __name__ == "__main__":
    main()
