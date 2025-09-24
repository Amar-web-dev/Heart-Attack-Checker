print("CEK PENYAKIT SERANGAN JANTUNG")
print("-----------------------------")

# tanya nama
nama = input("Masukkan nama anda: ")

print("\nHai", nama + "!")
print("Jawab soalan dibawah dengan 'ya' atau 'tidak'")
print("==========================================")

# soalan simptom
sakit_dada = input("Adakah anda rasa sakit dada? ")
sesak_nafas = input("Adakah anda susah bernafas? ")
pusing = input("Adakah anda rasa pening? ")
berpeluh = input("Adakah anda berpeluh banyak walaupun tak panas? ")

# logik simple
if sakit_dada.lower() == "ya" and sesak_nafas.lower() == "ya":
    print("\n", nama, "ANDA MUNGKIN ADA SERANGAN JANTUNG! segera berjumpa doktor!")
elif sakit_dada.lower() == "ya" or sesak_nafas.lower() == "ya" or pusing.lower() == "ya" or berpeluh.lower() == "ya":
    print("\n", nama, "Anda mempunyai simptom serangan jantung, anda disarankan untuk berjumpa doktor.")
else:
    print("\n", nama, "anda nampak sihat, tapi kalau rasa tidak ok, sila pergi klinik.")