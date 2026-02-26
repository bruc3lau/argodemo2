import argparse
import os
import json

def main():
    parser = argparse.ArgumentParser(description='Argo Node Example (Python)')
    parser.add_argument('--input-text', type=str, required=True, help='Input text for the node')
    parser.add_argument('--output-path', type=str, default="/tmp/results.json", help='Path to output file')
    
    args = parser.parse_args()
    
    print(f"Starting Argo Python Node processing...")
    print(f"Received input: {args.input_text}")
    
    # Simulate some processing
    processed_text = args.input_text.upper()
    word_count = len(args.input_text.split())
    
    # Prepare result payload
    result = {
        "original": args.input_text,
        "processed": processed_text,
        "word_count": word_count,
        "status": "success"
    }
    
    # Ensure output directory exists (Argo usually handles artifact directories, but good practice)
    os.makedirs(os.path.dirname(args.output_path), exist_ok=True)
    
    # Write output to the provided path so Argo can capture it as an artifact or parameter
    with open(args.output_path, 'w') as f:
        json.dump(result, f)
        
    print(f"Processing complete. Results saved to {args.output_path}")

if __name__ == "__main__":
    main()
