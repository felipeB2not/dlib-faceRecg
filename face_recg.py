import cv2
import face_recognition
import os

images = 'images'

imgfelipe = face_recognition.load_image_file(f'{images}/recTeste1.png')
imgTest = face_recognition.load_image_file(f'{images}/recTeste2.png')
imgFrancisco1 = face_recognition.load_image_file(f'{images}/francisco_with_beard.jpg')

# Carrega a primeira imagem da Pessoa A para obter os vetores
imgPessoaA_1 = face_recognition.load_image_file(f'{images}/recTeste1.png')
imgPessoaA_1 = cv2.cvtColor(imgPessoaA_1, cv2.COLOR_BGR2RGB)

# Carrega a segunda imagem da Pessoa A para teste
imgPessoaA_2 = face_recognition.load_image_file(f'{images}/recTeste2.png')
imgPessoaA_2 = cv2.cvtColor(imgPessoaA_2, cv2.COLOR_BGR2RGB)

# Carrega a imagem da Pessoa B para teste
imgPessoaB_1 = face_recognition.load_image_file(f'{images}/francisco_with_beard.jpg')
imgPessoaB_1 = cv2.cvtColor(imgPessoaB_1, cv2.COLOR_BGR2RGB)

# Calcula os vetores (face encoding) da primeira foto da Pessoa A
faceLoc_A1 = face_recognition.face_locations(imgPessoaA_1)[0]
encode_A1 = face_recognition.face_encodings(imgPessoaA_1)[0]

# Calcula os vetores das outras duas fotos para o teste
faceLoc_A2 = face_recognition.face_locations(imgPessoaA_2)[0]
encode_A2 = face_recognition.face_encodings(imgPessoaA_2)[0]

faceLoc_B1 = face_recognition.face_locations(imgPessoaB_1)[0]
encode_B1 = face_recognition.face_encodings(imgPessoaB_1)[0]

# Compara a foto 1 da Pessoa A com a foto 2 da Pessoa A
results_A_vs_A = face_recognition.compare_faces([encode_A1], encode_A2)
distance_A_vs_A = face_recognition.face_distance([encode_A1], encode_A2)

# Compara a foto 1 da Pessoa A com a foto da Pessoa B
results_A_vs_B = face_recognition.compare_faces([encode_A1], encode_B1)
distance_A_vs_B = face_recognition.face_distance([encode_A1], encode_B1)

# Imprime os vetores de cada foto
print('Vetor Pessoa A (Foto 1):', encode_A1)
print('Vetor Pessoa A (Foto 2):', encode_A2)
print('Vetor Pessoa B (Foto 1):', encode_B1)

# Imprime os resultados dos testes
print('Teste Pessoa A com Pessoa A:', results_A_vs_A, 'Distância:', distance_A_vs_A)
print('Teste Pessoa A com Pessoa B:', results_A_vs_B, 'Distância:', distance_A_vs_B)

cv2.imshow('felipe', imgfelipe)
cv2.imshow('test', imgTest)

cv2.imshow('Francisco with beard', imgFrancisco1)


cv2.waitKey(0)