"""
Dataset Management and Basic Analysis System
Author: Aliyu Peace
Matric: 22/40IA017
"""

# ================ PART 7: OOP - DataSet Class ================
class DataSet:
    """
    Class to handle dataset management and analysis
    """
    def __init__(self):
        """Initialize the dataset"""
        self.numerical_data = []
        self.categorical_data = []
        self.stats = {}
        self.unique_categories = set()
    
    # ================ PART 1: File Handling ================
    def load_numerical_data(self, filename="marks.txt"):
        """
        Read numerical data from file and store in variables
        Task 1: Variables & File Handling
        """
        try:
            # Task 2a: Handle file not found error
            with open(filename, 'r') as file:
                content = file.read().strip()
                
                # Task 2b: Handle empty file
                if not content:
                    print(f"Warning: {filename} is empty!")
                    return False
                
                # Read and convert each line to float
                lines = content.split('\n')
                self.numerical_data = []
                
                for line in lines:
                    line = line.strip()
                    if line:  # Skip empty lines
                        try:
                            # Convert to float for numerical data
                            self.numerical_data.append(float(line))
                        except ValueError:
                            # Task 2b: Handle invalid (non-numeric) values
                            print(f"Warning: Skipping non-numeric value: '{line}'")
                
                if not self.numerical_data:
                    print("No valid numerical data found!")
                    return False
                    
                print(f"✓ Loaded {len(self.numerical_data)} numerical values from {filename}")
                return True
                
        except FileNotFoundError:
            # Task 2a: Handle file not found
            print(f"Error: File '{filename}' not found!")
            return False
    
    def load_categorical_data(self, filename="courses.txt"):
        """
        Read categorical data from file
        Task 6: Sets for unique categories
        """
        try:
            with open(filename, 'r') as file:
                content = file.read().strip()
                
                if not content:
                    print(f"Warning: {filename} is empty!")
                    return False
                
                # Read categorical data
                lines = content.split('\n')
                self.categorical_data = []
                
                for line in lines:
                    line = line.strip()
                    if line:  # Skip empty lines
                        self.categorical_data.append(line)
                
                # Task 6a: Extract unique values using set
                self.unique_categories = set(self.categorical_data)
                
                print(f"✓ Loaded {len(self.categorical_data)} categorical values from {filename}")
                print(f"✓ Found {len(self.unique_categories)} unique categories")
                return True
                
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found!")
            return False
    
    # ================ PART 3 & 4: Functions with Operators & Loops ================
    def calculate_total(self, data):
        """
        Calculate total of numerical data
        Task 3a & 4a: Function with arithmetic operators
        """
        total = 0
        # Task 4b: Loop to traverse dataset
        for value in data:
            total += value  # Arithmetic operator +
        return total
    
    def calculate_average(self, data):
        """
        Calculate average of numerical data
        Task 3a & 4a: Function with arithmetic operators
        """
        if not data:
            return 0
        
        total = self.calculate_total(data)
        # Task 4b: Count data points for average
        count = len(data)
        average = total / count  # Arithmetic operator /
        return average
    
    def calculate_minimum(self, data):
        """
        Find minimum value in dataset
        Task 3a & 4a: Function
        """
        if not data:
            return None
        
        # Task 4b: Compare values to find minimum
        minimum = data[0]
        for value in data[1:]:
            if value < minimum:  # Comparison operator <
                minimum = value
        return minimum
    
    def calculate_maximum(self, data):
        """
        Find maximum value in dataset
        Task 3a & 4a: Function
        """
        if not data:
            return None
        
        # Task 4b: Compare values to find maximum
        maximum = data[0]
        for value in data[1:]:
            if value > maximum:  # Comparison operator >
                maximum = value
        return maximum
    
    # ================ PART 5: Conditional Statements ================
    def evaluate_performance(self, average, threshold=70):
        """
        Evaluate performance based on average
        Task 5: Conditional statements
        """
        if average >= threshold:
            return "High Performance"
        else:
            return "Needs Improvement"
    
    # ================ PART 7: OOP Methods ================
    def calculate_statistics(self):
        """
        Calculate all statistics for numerical data
        Task 7a: OOP method
        """
        if not self.numerical_data:
            print("No numerical data to analyze!")
            return False
        
        # Calculate all statistics
        self.stats = {
            'total': self.calculate_total(self.numerical_data),
            'average': self.calculate_average(self.numerical_data),
            'minimum': self.calculate_minimum(self.numerical_data),
            'maximum': self.calculate_maximum(self.numerical_data),
            'count': len(self.numerical_data)
        }
        
        # Evaluate performance
        self.stats['performance'] = self.evaluate_performance(self.stats['average'])
        
        print("✓ Statistics calculated successfully")
        return True
    
    def display_results(self):
        """
        Display analysis results
        Task 7a: OOP method
        """
        print("\n" + "="*50)
        print("DATASET ANALYSIS RESULTS")
        print("="*50)
        
        if not self.stats:
            print("No statistics available. Run calculate_statistics() first.")
            return
        
        print("\n📊 NUMERICAL DATA ANALYSIS")
        print("-"*30)
        print(f"Dataset size: {self.stats['count']} values")
        print(f"Total: {self.stats['total']:.2f}")
        print(f"Average: {self.stats['average']:.2f}")
        print(f"Minimum: {self.stats['minimum']}")
        print(f"Maximum: {self.stats['maximum']}")
        print(f"Performance: {self.stats['performance']}")
        
        print("\n📝 CATEGORICAL DATA ANALYSIS")
        print("-"*30)
        print(f"Total categories: {len(self.categorical_data)}")
        print(f"Unique categories: {len(self.unique_categories)}")
        print("Unique values:", sorted(self.unique_categories))
    
    # ================ PART 8: Saving Results ================
    def save_report(self, filename="analysis_report.txt"):
        """
        Save computed statistics to a report file
        Task 8: File Handling - Saving results
        """
        if not self.stats:
            print("No statistics to save!")
            return False
        
        try:
            with open(filename, 'w') as file:
                file.write("="*50 + "\n")
                file.write("DATASET ANALYSIS REPORT\n")
                file.write("="*50 + "\n\n")
                
                file.write("NUMERICAL DATA ANALYSIS\n")
                file.write("-"*30 + "\n")
                file.write(f"Dataset size: {self.stats['count']} values\n")
                file.write(f"Total: {self.stats['total']:.2f}\n")
                file.write(f"Average: {self.stats['average']:.2f}\n")
                file.write(f"Minimum: {self.stats['minimum']}\n")
                file.write(f"Maximum: {self.stats['maximum']}\n")
                file.write(f"Performance: {self.stats['performance']}\n\n")
                
                file.write("CATEGORICAL DATA ANALYSIS\n")
                file.write("-"*30 + "\n")
                file.write(f"Total categories: {len(self.categorical_data)}\n")
                file.write(f"Unique categories: {len(self.unique_categories)}\n")
                file.write(f"Unique values: {sorted(self.unique_categories)}\n")
                
                file.write("\n" + "="*50 + "\n")
                file.write("Report generated by Dataset Management System\n")
                file.write("="*50 + "\n")
            
            print(f"✓ Report saved to {filename}")
            return True
            
        except Exception as e:
            print(f"Error saving report: {e}")
            return False

# ================ Helper Functions for Testing ================
def create_sample_files():
    """Create sample data files for testing"""
    # Sample numerical data (marks)
    marks_data = """75
82
68
90
85
72
95
88
79
91
65
78"""
    
    # Sample categorical data (courses)
    courses_data = """GSE301
CSC101
STA101
MAT101
CSC101
GSE301
STA101
MAT101
CSC201
STA201
GSE301
CSC101"""
    
    # Write to files
    try:
        with open("marks.txt", "w") as f:
            f.write(marks_data)
        
        with open("courses.txt", "w") as f:
            f.write(courses_data)
        
        print("✓ Sample files created: marks.txt and courses.txt")
        return True
    except Exception as e:
        print(f"Error creating sample files: {e}")
        return False

# ================ Main Program Execution ================
def main():
    """Main function to run the dataset analysis system"""
    print("="*50)
    print("DATASET MANAGEMENT AND ANALYSIS SYSTEM")
    print("="*50)
    
    # Create sample files (optional - remove if you have your own files)
    create_sample = input("Create sample data files? (yes/no): ").lower()
    if create_sample in ['yes', 'y']:
        create_sample_files()
    
    # Task 7b: Create object of DataSet class
    dataset = DataSet()
    
    print("\n" + "-"*50)
    print("LOADING DATA FILES")
    print("-"*50)
    
    # Load numerical data
    numerical_file = input("Enter numerical data filename (default: marks.txt): ").strip()
    if not numerical_file:
        numerical_file = "marks.txt"
    
    if not dataset.load_numerical_data(numerical_file):
        print("Failed to load numerical data. Exiting.")
        return
    
    # Load categorical data
    categorical_file = input("Enter categorical data filename (default: courses.txt): ").strip()
    if not categorical_file:
        categorical_file = "courses.txt"
    
    if not dataset.load_categorical_data(categorical_file):
        print("Warning: Could not load categorical data.")
    
    print("\n" + "-"*50)
    print("ANALYZING DATA")
    print("-"*50)
    
    # Calculate statistics
    if not dataset.calculate_statistics():
        print("Failed to calculate statistics. Exiting.")
        return
    
    # Display results
    dataset.display_results()
    
    # Save report
    print("\n" + "-"*50)
    print("SAVING REPORT")
    print("-"*50)
    
    save_report = input("Save analysis report? (yes/no): ").lower()
    if save_report in ['yes', 'y']:
        report_file = input("Enter report filename (default: analysis_report.txt): ").strip()
        if not report_file:
            report_file = "analysis_report.txt"
        dataset.save_report(report_file)
    
    print("\n" + "="*50)
    print("ANALYSIS COMPLETE!")
    print("="*50)

# Run the program
if __name__ == "__main__":
    main()