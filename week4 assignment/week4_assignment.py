# Week 4 Python Assignment - File Handling and Exception Handling
# Student: Hlomohang Sethunts'a
# Date: 20 /08 /2025

import os
import json
from datetime import datetime

# =============================================================================
# PART 1: FILE READ & WRITE CHALLENGE 🖋️
# =============================================================================

class FileProcessor:
    """A class to handle file reading and writing operations with modifications"""
    
    def __init__(self):
        self.processed_files_log = []
    
    def create_sample_data(self):
        """Create sample input files for demonstration"""
        
        # Create a text file with sample content
        sample_text = """Welcome to Python File Handling!
This is a sample text file for our assignment.
Python makes file operations easy and efficient.
We can read, write, and modify files with simple commands.
Error handling ensures our programs are robust.
File processing is essential for data management.
Learning these skills will make you a better programmer."""
        
        try:
            with open('input_text.txt', 'w') as file:
                file.write(sample_text)
            print("✓ Created input_text.txt")
        except Exception as e:
            print(f"Error creating sample text file: {e}")
        
        # Create a CSV-style data file
        csv_data = """Name,Age,City,Occupation
John Doe,28,New York,Engineer
Jane Smith,34,Los Angeles,Designer
Bob Johnson,45,Chicago,Manager
Alice Brown,29,Houston,Developer
Charlie Davis,38,Phoenix,Analyst"""
        
        try:
            with open('input_data.csv', 'w') as file:
                file.write(csv_data)
            print("✓ Created input_data.csv")
        except Exception as e:
            print(f"Error creating sample CSV file: {e}")
    
    def process_text_file(self, input_filename, output_filename):
        """
        Process a text file by:
        - Converting to uppercase
        - Adding line numbers
        - Adding word count statistics
        """
        try:
            # Read the input file
            with open(input_filename, 'r') as input_file:
                lines = input_file.readlines()
            
            # Process the content
            processed_lines = []
            total_words = 0
            
            for i, line in enumerate(lines, 1):
                line = line.strip()
                word_count = len(line.split())
                total_words += word_count
                
                # Add line number and convert to uppercase
                processed_line = f"{i:02d}. {line.upper()}\n"
                processed_lines.append(processed_line)
            
            # Write to output file with statistics
            with open(output_filename, 'w') as output_file:
                output_file.write("PROCESSED TEXT FILE\n")
                output_file.write("=" * 50 + "\n")
                output_file.write(f"Original file: {input_filename}\n")
                output_file.write(f"Processed on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                output_file.write("=" * 50 + "\n\n")
                
                # Write processed lines
                for line in processed_lines:
                    output_file.write(line)
                
                # Add statistics
                output_file.write("\n" + "=" * 50 + "\n")
                output_file.write("STATISTICS:\n")
                output_file.write(f"Total lines: {len(lines)}\n")
                output_file.write(f"Total words: {total_words}\n")
                output_file.write(f"Average words per line: {total_words/len(lines):.1f}\n")
            
            # Log the operation
            self.processed_files_log.append({
                'input': input_filename,
                'output': output_filename,
                'type': 'text_processing',
                'timestamp': datetime.now().isoformat(),
                'lines_processed': len(lines),
                'words_processed': total_words
            })
            
            return True, f"Successfully processed {input_filename} -> {output_filename}"
            
        except FileNotFoundError:
            return False, f"Input file '{input_filename}' not found"
        except PermissionError:
            return False, f"Permission denied accessing files"
        except Exception as e:
            return False, f"Unexpected error: {e}"
    
    def process_csv_file(self, input_filename, output_filename):
        """
        Process a CSV file by:
        - Converting names to title case
        - Adding age categories
        - Sorting by age
        """
        try:
            with open(input_filename, 'r') as input_file:
                lines = input_file.readlines()
            
            if not lines:
                return False, "Input file is empty"
            
            # Parse header
            header = lines[0].strip().split(',')
            data_lines = lines[1:]
            
            # Process data
            processed_data = []
            for line in data_lines:
                parts = line.strip().split(',')
                if len(parts) >= 4:
                    name = parts[0].title()  # Convert to title case
                    age = int(parts[1])
                    city = parts[2]
                    occupation = parts[3]
                    
                    # Add age category
                    if age < 30:
                        age_category = "Young"
                    elif age < 40:
                        age_category = "Middle"
                    else:
                        age_category = "Senior"
                    
                    processed_data.append((name, age, city, occupation, age_category))
            
            # Sort by age
            processed_data.sort(key=lambda x: x[1])
            
            # Write processed data
            with open(output_filename, 'w') as output_file:
                output_file.write("PROCESSED CSV DATA\n")
                output_file.write("=" * 60 + "\n")
                output_file.write(f"Original file: {input_filename}\n")
                output_file.write(f"Processed on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                output_file.write("=" * 60 + "\n\n")
                
                # Write header
                output_file.write(f"{'Name':<15} {'Age':<5} {'City':<12} {'Occupation':<12} {'Category':<10}\n")
                output_file.write("-" * 60 + "\n")
                
                # Write data
                for name, age, city, occupation, category in processed_data:
                    output_file.write(f"{name:<15} {age:<5} {city:<12} {occupation:<12} {category:<10}\n")
                
                # Statistics
                avg_age = sum(person[1] for person in processed_data) / len(processed_data)
                output_file.write("\n" + "=" * 60 + "\n")
                output_file.write("STATISTICS:\n")
                output_file.write(f"Total records: {len(processed_data)}\n")
                output_file.write(f"Average age: {avg_age:.1f}\n")
                
                # Age distribution
                young = sum(1 for p in processed_data if p[4] == "Young")
                middle = sum(1 for p in processed_data if p[4] == "Middle")
                senior = sum(1 for p in processed_data if p[4] == "Senior")
                
                output_file.write(f"Age distribution - Young: {young}, Middle: {middle}, Senior: {senior}\n")
            
            # Log the operation
            self.processed_files_log.append({
                'input': input_filename,
                'output': output_filename,
                'type': 'csv_processing',
                'timestamp': datetime.now().isoformat(),
                'records_processed': len(processed_data)
            })
            
            return True, f"Successfully processed CSV {input_filename} -> {output_filename}"
            
        except FileNotFoundError:
            return False, f"Input file '{input_filename}' not found"
        except ValueError as e:
            return False, f"Data format error: {e}"
        except Exception as e:
            return False, f"Unexpected error: {e}"
    
    def save_processing_log(self):
        """Save the processing log to a JSON file"""
        try:
            with open('processing_log.json', 'w') as log_file:
                json.dump(self.processed_files_log, log_file, indent=2)
            print("✓ Processing log saved to processing_log.json")
        except Exception as e:
            print(f"Error saving log: {e}")

# =============================================================================
# PART 2: ERROR HANDLING LAB 🧪
# =============================================================================

class FileErrorHandler:
    """A class to demonstrate comprehensive error handling for file operations"""
    
    def __init__(self):
        self.error_log = []
    
    def log_error(self, error_type, filename, error_message):
        """Log errors with timestamp"""
        error_entry = {
            'timestamp': datetime.now().isoformat(),
            'error_type': error_type,
            'filename': filename,
            'message': error_message
        }
        self.error_log.append(error_entry)
    
    def safe_file_reader(self, filename):
        """
        Safely read a file with comprehensive error handling
        Returns: (success: bool, content: str, error_message: str)
        """
        try:
            # Check if file exists
            if not os.path.exists(filename):
                error_msg = f"File '{filename}' does not exist"
                self.log_error("FileNotFoundError", filename, error_msg)
                return False, None, error_msg
            
            # Check if it's actually a file (not a directory)
            if not os.path.isfile(filename):
                error_msg = f"'{filename}' is not a file"
                self.log_error("InvalidFileError", filename, error_msg)
                return False, None, error_msg
            
            # Check file permissions
            if not os.access(filename, os.R_OK):
                error_msg = f"No read permission for '{filename}'"
                self.log_error("PermissionError", filename, error_msg)
                return False, None, error_msg
            
            # Check file size (prevent reading extremely large files)
            file_size = os.path.getsize(filename)
            if file_size > 10 * 1024 * 1024:  # 10MB limit
                error_msg = f"File '{filename}' is too large ({file_size} bytes)"
                self.log_error("FileSizeError", filename, error_msg)
                return False, None, error_msg
            
            # Attempt to read the file
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
                return True, content, "File read successfully"
                
        except FileNotFoundError:
            error_msg = f"File '{filename}' not found"
            self.log_error("FileNotFoundError", filename, error_msg)
            return False, None, error_msg
            
        except PermissionError:
            error_msg = f"Permission denied accessing '{filename}'"
            self.log_error("PermissionError", filename, error_msg)
            return False, None, error_msg
            
        except UnicodeDecodeError as e:
            error_msg = f"Cannot decode '{filename}': {e}"
            self.log_error("UnicodeDecodeError", filename, error_msg)
            return False, None, error_msg
            
        except IsADirectoryError:
            error_msg = f"'{filename}' is a directory, not a file"
            self.log_error("IsADirectoryError", filename, error_msg)
            return False, None, error_msg
            
        except OSError as e:
            error_msg = f"OS error reading '{filename}': {e}"
            self.log_error("OSError", filename, error_msg)
            return False, None, error_msg
            
        except Exception as e:
            error_msg = f"Unexpected error reading '{filename}': {e}"
            self.log_error("UnexpectedError", filename, error_msg)
            return False, None, error_msg
    
    def interactive_file_reader(self):
        """Interactive function to ask user for filename and handle errors"""
        print("\n" + "=" * 50)
        print("INTERACTIVE FILE READER")
        print("=" * 50)
        print("Enter filenames to read (type 'quit' to exit)")
        print("Try these test cases:")
        print("- Existing file: 'input_text.txt'")
        print("- Non-existing file: 'nonexistent.txt'")
        print("- Directory: '.' or '..'")
        print("-" * 50)
        
        while True:
            try:
                filename = input("\nEnter filename: ").strip()
                
                if filename.lower() in ['quit', 'exit', 'q']:
                    print("Goodbye!")
                    break
                
                if not filename:
                    print("❌ Please enter a valid filename")
                    continue
                
                # Attempt to read the file
                success, content, message = self.safe_file_reader(filename)
                
                if success:
                    print(f"✅ {message}")
                    print(f"📄 File size: {len(content)} characters")
                    print(f"📝 Lines: {content.count(chr(10)) + 1}")
                    print(f"🔤 Words: {len(content.split())}")
                    
                    # Show preview of content
                    if len(content) > 200:
                        print(f"📖 Preview (first 200 chars):\n{content[:200]}...")
                    else:
                        print(f"📖 Content:\n{content}")
                else:
                    print(f"❌ Error: {message}")
                    
                    # Suggest corrections for common issues
                    if "not found" in message.lower():
                        # List similar files
                        directory = os.path.dirname(filename) or "."
                        try:
                            files = [f for f in os.listdir(directory) 
                                   if os.path.isfile(os.path.join(directory, f))]
                            if files:
                                print(f"💡 Available files in current directory: {', '.join(files[:5])}")
                        except:
                            pass
                    elif "directory" in message.lower():
                        print("💡 Tip: Make sure you're specifying a file, not a directory")
                    elif "permission" in message.lower():
                        print("💡 Tip: Check file permissions or run as administrator")
                
            except KeyboardInterrupt:
                print("\n\nOperation cancelled by user")
                break
            except EOFError:
                print("\n\nEnd of input detected")
                break
            except Exception as e:
                print(f"❌ Unexpected error in interactive mode: {e}")
    
    def save_error_log(self):
        """Save error log to file"""
        if self.error_log:
            try:
                with open('error_log.json', 'w') as log_file:
                    json.dump(self.error_log, log_file, indent=2)
                print(f"✓ Error log saved to error_log.json ({len(self.error_log)} errors logged)")
            except Exception as e:
                print(f"Error saving error log: {e}")
        else:
            print("✓ No errors to log")

# =============================================================================
# MAIN PROGRAM
# =============================================================================

def main():
    """Main function to run both parts of the assignment"""
    print("🐍 WEEK 4 PYTHON ASSIGNMENT")
    print("File Handling and Exception Handling")
    print("=" * 50)
    
    # Part 1: File Read & Write Challenge
    print("\n📝 PART 1: FILE READ & WRITE CHALLENGE")
    print("-" * 40)
    
    processor = FileProcessor()
    
    # Create sample files
    print("Creating sample files...")
    processor.create_sample_data()
    
    # Process text file
    print("\nProcessing text file...")
    success, message = processor.process_text_file('input_text.txt', 'output_text.txt')
    print(f"{'✅' if success else '❌'} {message}")
    
    # Process CSV file
    print("\nProcessing CSV file...")
    success, message = processor.process_csv_file('input_data.csv', 'output_data.txt')
    print(f"{'✅' if success else '❌'} {message}")
    
    # Save processing log
    processor.save_processing_log()
    
    # Part 2: Error Handling Lab
    print("\n🧪 PART 2: ERROR HANDLING LAB")
    print("-" * 40)
    
    error_handler = FileErrorHandler()
    
    # Demonstrate error handling with known test cases
    print("\nTesting error handling with various scenarios...")
    
    test_cases = [
        ('input_text.txt', 'Existing file'),
        ('nonexistent.txt', 'Non-existing file'),
        ('', 'Empty filename'),
        ('.', 'Directory instead of file')
    ]
    
    for filename, description in test_cases:
        print(f"\nTest: {description} - '{filename}'")
        success, content, message = error_handler.safe_file_reader(filename)
        print(f"{'✅' if success else '❌'} {message}")
    
    # Interactive mode
    print(f"\n🎮 Starting interactive mode...")
    error_handler.interactive_file_reader()
    
    # Save error log
    error_handler.save_error_log()
    
    print("\n🎉 Assignment completed!")
    print("Files created:")
    print("- input_text.txt (sample text file)")
    print("- input_data.csv (sample CSV file)")
    print("- output_text.txt (processed text)")
    print("- output_data.txt (processed CSV)")
    print("- processing_log.json (file operations log)")
    print("- error_log.json (error handling log)")

if __name__ == "__main__":
    main()