import { initializeApp } from "firebase/app";
import { getAuth, GoogleAuthProvider, signInWithPopup } from "firebase/auth";

// PASTE YOUR CONFIG FROM FIREBASE CONSOLE HERE
const firebaseConfig = {
  apiKey: "AIzaSyD5fTyQOIrwlSP5KgVr1AcGUx80Z9C3o1g",
  authDomain: "my-byoc-copilot-5478a.firebaseapp.com",
  projectId: "my-byoc-copilot-5478a",
  storageBucket: "my-byoc-copilot-5478a.firebasestorage.app",
  messagingSenderId: "632610288848",
  appId: "1:632610288848:web:6d745e177d00e74466dad5"
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
export const googleProvider = new GoogleAuthProvider();

export const signInWithGoogle = async () => {
  try {
    const result = await signInWithPopup(auth, googleProvider);
    return result.user;
  } catch (error) {
    alert("Firebase Auth Error: " + error.message);
    console.error(error);
  }
};
