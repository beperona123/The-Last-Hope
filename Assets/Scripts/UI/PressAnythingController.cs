using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace TheLastHope.UI
{
    public class PressAnythingController : MonoBehaviour
    {
        void Update()
        {
            if (Input.anyKey)
            {
                SceneManager.LoadScene(Scenes.MainMenu);
            }
        }
    }
}
