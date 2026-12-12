using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace TheLastHope.UI
{
    public class Configurar : MonoBehaviour
    {
        public void SobreOJogo()
        {
            SceneManager.LoadScene(Scenes.AboutGame);
        }

        public void ComoJogar()
        {
            SceneManager.LoadScene(Scenes.HowToPlay);
        }

        public void Voltar()
        {
            SceneManager.LoadScene(Scenes.MainMenu);
        }
        public void ChangeToCredits()
        {
            SceneManager.LoadScene(Scenes.Credits);
        }

        public void VoltarOptions()
        {
            SceneManager.LoadScene(Scenes.Options);
        }
        public void ChangeToConfigurations()
        {
            SceneManager.LoadScene(Scenes.Settings);
        }
    }
}
