#This Python code generates various forms and combinations of the words you provide and saves them into a text file.
import itertools
import os

print("Welcome to Target Pass")
print("This program was created by Captain Sparrow")
reply= input("Enter y to start:")

if reply == "y" :

    def generate_all_passwords(characters, length):
        """Generates all possible passwords of a given length from a set of characters."""
        passwords = [''.join(p) for p in itertools.product(characters, repeat=length)]
        return passwords

    # --- بخش اصلی کد ---
    try:
        # ۱. گرفتن کاراکترهای مجاز از کاربر
        allowed_characters = input("Enter the set of characters to use for password generation (e.g., abcdef0123!@#): ")
        if not allowed_characters:
            print("Error: No characters provided. Exiting.")
            exit()
        print(f"Using characters: {allowed_characters}")
        print(f"Number of allowed characters: {len(allowed_characters)}")

        # ۲. گرفتن رنج طول رمز عبور از کاربر
        min_length = 0
        max_length = 0
        while True:
            try:
                length_input = input("Enter the desired password length range (e.g., '4-6' or '5'): ")
                if '-' in length_input:
                    parts = length_input.split('-')
                    if len(parts) == 2:
                        min_length = int(parts[0])
                        max_length = int(parts[1])
                        if min_length <= 0 or max_length <= 0:
                            print("Error: Minimum and maximum lengths must be positive integers.")
                        elif min_length > max_length:
                            print("Error: Minimum length cannot be greater than maximum length.")
                        else:
                            break # ورودی معتبر است
                    else:
                        print("Invalid range format. Please use 'min-max' or a single number.")
                else:
                    min_length = max_length = int(length_input)
                    if min_length <= 0:
                        print("Error: Password length must be a positive integer.")
                    else:
                        break # ورودی معتبر است

            except ValueError:
                print("Invalid input. Please enter numbers for length.")

        print(f"Generating passwords with lengths from {min_length} to {max_length}...")

        all_generated_passwords = []
        total_combinations_to_generate = 0

        # محاسبه تعداد کل ترکیبات برای هشدار دادن به کاربر
        for length in range(min_length, max_length + 1):
            # تعداد حالات برای یک طول مشخص: (تعداد کاراکترها) ^ (طول)
            combinations_for_this_length = len(allowed_characters) ** length
            total_combinations_to_generate += combinations_for_this_length

            # هشدار برای طول‌های بالا
            if length > 4 or total_combinations_to_generate > 1_000_000: # حد تقریبی برای هشدار
                print(f"\n--- WARNING ---")
                print(f"Generating all combinations for length {length} will result in approximately {combinations_for_this_length:,} passwords.")
                print(f"The total number of passwords to generate will be around {total_combinations_to_generate:,}.")
                print(f"This operation might take a very long time and consume significant memory.")
                confirm = input("Are you sure you want to continue? (yes/no): ").lower()
                if confirm != 'yes':
                    print("Operation cancelled by user.")
                    exit()
                # بعد از تایید، هشدار برای طول‌های بالاتر را دوباره فعال نمی‌کنیم
                # اگر کاربر 'no' را انتخاب کرد، حلقه break می‌شود و ادامه نمی‌یابد
                # اگر 'yes' را انتخاب کرد، ما دوباره به حلقه for برمی‌گردیم تا طول بعدی را چک کنیم

        # ۳. تولید تمام ترکیب‌های ممکن در رنج طول مشخص شده
        print(f"\nStarting password generation...")
        for length in range(min_length, max_length + 1):
            print(f"Generating passwords of length {length}...")
            passwords_for_current_length = generate_all_passwords(allowed_characters, length)
            all_generated_passwords.extend(passwords_for_current_length)
            print(f"Generated {len(passwords_for_current_length):,} passwords of length {length}. Total so far: {len(all_generated_passwords):,}")

        print(f"\n--- Generation Complete ---")
        print(f"Total unique passwords generated: {len(all_generated_passwords):,}")

        # ۴. پرسیدن نام فایل از کاربر و ذخیره
        if all_generated_passwords:
            file_name = input("Enter the name for the password file (e.g., all_passwords.txt): ")
            if not file_name.lower().endswith(".txt"):
                file_name += ".txt"

            current_directory = os.path.dirname(os.path.abspath(__file__))
            full_path = os.path.join(current_directory, file_name)

            try:
                with open(full_path, "w", encoding="utf-8") as file:
                    for pwd in all_generated_passwords:
                        file.write(pwd + "\n")
                print(f"SUCCESS: All generated passwords saved to: {full_path}")
            except Exception as e:
                print(f"ERROR: Could not save password file '{file_name}'. Reason: {e}")
        else:
            print("No passwords were generated.")

    except ImportError:
        print("Error: Required modules ('itertools', 'os') not found. Please ensure they are available.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        try:
            print(f"Current working directory might be: {os.getcwd()}")
        except:
            pass
