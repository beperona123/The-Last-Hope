using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;
using TheLastHope.Items;
using TheLastHope.Player;

namespace TheLastHope.UI
{
    public class Pause : MonoBehaviour
    {
        public bool gamePaused = false;
        private GameObject pauseMenuUI;
        private GameObject inGameUI;

        private Inventory inventory;
        private CharacterControl player;
        void Start()
        {
            inventory = FindAnyObjectByType<Inventory>();
            player = FindAnyObjectByType<CharacterControl>();
            pauseMenuUI = GameObject.Find("PauseMenu");
            inGameUI = GameObject.Find("In-Game");
            pauseMenuUI.SetActive(false);
            inGameUI.SetActive(true);
            gamePaused = false;

        }


        void Update()
        {
            if (Input.GetKeyDown(KeyCode.Escape))
            {
                if (gamePaused)
                {
                    Resume();
                }
                else
                {
                    if (!inventory.inventoryOpen)
                    {
                        Paused();
                    }

                }
            }
        }

        public void Resume()
        {
            pauseMenuUI.SetActive(false);
            inGameUI.SetActive(true);
            gamePaused = false;
            player.talking = false;

        }

        public void Paused()
        {
            pauseMenuUI.SetActive(true);
            inGameUI.SetActive(false);
            gamePaused = true;
            player.talking = true;

        }

        public void VoltarMenu()
        {
            SceneManager.LoadScene(Scenes.MainMenu);
        }
    }
}
