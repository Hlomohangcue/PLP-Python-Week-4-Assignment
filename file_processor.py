# File Processing Challenge Solution

# Step 1: Create input.txt with sample content
def create_input_file():
    """Create the input.txt file with sample content"""
    sample_text = """Python is a versatile programming language.
It's widely used in web development, data science, and automation.
File handling is an essential skill for any programmer.
Reading and writing files allows programs to persist data.
This challenge demonstrates basic file operations in Python."""
    
    try:
        with open('input.txt', 'w') as file:
            file.write(sample_text)
        print("✓ input.txt created successfully!")
    except Exception as e:
        print(f"Error creating input.txt: {e}")
        return False
    return True

# Step 2: Process the file content
def process_file():
    """Read input.txt, process content, and write to output.txt"""
    try:
        # Read the contents of input.txt
        with open('input.txt', 'r') as input_file:
            content = input_file.read()
        
        # Count the number of words
        word_count = len(content.split())
        
        # Convert all text to uppercase
        uppercase_content = content.upper()
        
        # Write processed text and word count to output.txt
        with open('output.txt', 'w') as output_file:
            output_file.write("PROCESSED TEXT:\n")
            output_file.write("=" * 50 + "\n")
            output_file.write(uppercase_content)
            output_file.write("\n\n" + "=" * 50 + "\n")
            output_file.write(f"TOTAL WORD COUNT: {word_count}\n")
        
        return word_count
        
    except FileNotFoundError:
        print("Error: input.txt not found. Make sure the file exists.")
        return None
    except Exception as e:
        print(f"Error processing file: {e}")
        return None

# Main execution
def main():
    """Main function to execute the challenge"""
    print("File Processing Challenge")
    print("=" * 30)
    
    # Step 1: Create input file
    if create_input_file():
        
        # Step 2: Process the file
        word_count = process_file()
        
        if word_count is not None:
            # Step 3: Print success message
            print("✓ File processing completed successfully!")
            print(f"✓ Processed {word_count} words from input.txt")
            print("✓ Results saved to output.txt")
            
            # Optional: Display the results
            print("\nPreview of output.txt:")
            print("-" * 30)
            try:
                with open('output.txt', 'r') as file:
                    print(file.read())
            except Exception as e:
                print(f"Error reading output file: {e}")
        else:
            print("✗ File processing failed!")
    else:
        print("✗ Failed to create input file!")

# Run the program
if __name__ == "__main__":
    main()