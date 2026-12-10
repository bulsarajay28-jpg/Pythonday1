try:
    file = open("sample.txt", "w")
    file.write("Hello, Python!")
    print("Data written successfully.")

except Exception as e:
    print("Error:", e)

finally:
    file.close()
    print("File closed successfully.")