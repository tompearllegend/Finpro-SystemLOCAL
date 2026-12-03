import { initializeApp } from "firebase/app";
import { getFirestore, connectFirestoreEmulator } from "firebase/firestore";
import { getAuth, connectAuthEmulator } from "firebase/auth"; // Importación necesaria

const firebaseConfig = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY,
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN,
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID,
  storageBucket: import.meta.env.VITE_FIREBASE_STORAGE_BUCKET,
  messagingSenderId: import.meta.env.VITE_FIREBASE_MESSAGING_SENDER_ID,
  appId: import.meta.env.VITE_FIREBASE_APP_ID
};

// Inicializar Firebase
const app = initializeApp(firebaseConfig);

// Inicializar los servicios
const db = getFirestore(app);
const auth = getAuth(app); 

// 🛡️ MODO MAQUETA : Conectar a emuladores locales si estamos en localhost
if (window.location.hostname === "localhost") {
  console.log("🛠️ Conectando Firebase a Emuladores Locales (Modo Maqueta)");
  
  // Conecta Firestore al emulador local en el puerto 8080
  connectFirestoreEmulator(db, '127.0.0.1', 8080);
  
  // Conecta Auth al emulador local en el puerto 9099
  connectAuthEmulator(auth, 'http://127.0.0.1:9099', { disableWarnings: true });
}

// Exportar ambos para que AdminVentasView.jsx y el resto del sistema los pueda usar
export { db, auth };