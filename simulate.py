import os
import time
from deduplicator import Deduplicator # Import your Deduplicator class

def run_simulation(data_directory):
    deduplicator = Deduplicator(min_block_size=4096, max_block_size=65536, window_size=64) # Adjust parameters as needed

    total_logical_size = 0
    total_physical_size_after_dedup = 0
    processed_files_count = 0

    print(f"Starting deduplication simulation for directory: {data_directory}")
    start_time = time.time()

    for root, _, files in os.walk(data_directory):
        for file_name in files:
            file_path = os.path.join(root, file_name)
            if os.path.isfile(file_path): # Ensure it's a file
                try:
                    logical_size, physical_size_this_file = deduplicator.process_file(file_path)
                    total_logical_size += logical_size
                    total_physical_size_after_dedup += physical_size_this_file
                    processed_files_count += 1
                    print(f"Processed: {file_path} (Logical: {logical_size/1024:.2f} KB, Physical: {physical_size_this_file/1024:.2f} KB unique)")
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")

    end_time = time.time()
    processing_time = end_time - start_time # In seconds

    dedup_percentage = deduplicator.calculate_deduplication_metrics(
        total_logical_size, total_physical_size_after_dedup
    )

    print("\n--- Simulation Results ---")
    print(f"Total files processed: {processed_files_count}")
    print(f"Total logical data size: {total_logical_size / (1024*1024):.2f} MB")
    print(f"Total physical unique data stored: {total_physical_size_after_dedup / (1024*1024):.2f} MB")
    print(f"Deduplication Percentage: {dedup_percentage:.2f}%")
    print(f"Total processing time: {processing_time:.2f} seconds ({processing_time/60:.2f} minutes)")
    print(f"Number of unique blocks stored: {len(deduplicator.unique_blocks)}")
    print(f"Average block size: {(total_physical_size_after_dedup / len(deduplicator.unique_blocks)) if deduplicator.unique_blocks else 0:.2f} bytes")


if __name__ == "__main__":
    # Create a dummy data directory for testing
    if not os.path.exists("test_data"):
        os.makedirs("test_data")
        with open("test_data/file1.txt", "w") as f:
            f.write("This is a sample text for deduplication simulation. " * 100 + "Unique part 1.")
        with open("test_data/file2.txt", "w") as f:
            f.write("This is a sample text for deduplication simulation. " * 100 + "Unique part 2.")
        with open("test_data/file3.txt", "w") as f:
            f.write("This is another sample text with different content. " * 50)
        with open("test_data/file4.txt", "w") as f:
            f.write("This is a sample text for deduplication simulation. " * 100 + "Unique part 3.")
        print("Created dummy 'test_data' directory with sample files.")

    # Run the simulation on the dummy data
    run_simulation("test_data")

    # Example of reconstructing a file (optional)
    # output_reconstructed_path = "reconstructed_file1.txt"
    # if deduplicator.reconstruct_file("test_data/file1.txt", output_reconstructed_path):
    #     print(f"\nReconstructed test_data/file1.txt to {output_reconstructed_path}")
    #     # You can compare content:
    #     # with open("test_data/file1.txt", "rb") as orig, open(output_reconstructed_path, "rb") as recon:
    #     #     print(f"Content matches: {orig.read() == recon.read()}")