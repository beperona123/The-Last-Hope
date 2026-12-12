using System;
using UnityEngine;
using UnityEngine.UI;
using TheLastHope.Save;

namespace TheLastHope.UI
{
    public class DisableLoadButton : MonoBehaviour
    {
        private const string Chapter1Button = "Chapter 1";
        private const string Chapter2Button = "Chapter 2";
        private const string LoadButton = "Load";

        private void Start()
        {
            Button button = GetComponent<Button>();
            PlayerData save = SaveSystem.CheckChaptersDisabled();

            if (save == null)
            {
                button.interactable = false;
                return;
            }

            switch (gameObject.name)
            {
                case Chapter1Button:
                    button.interactable = Array.IndexOf(Scenes.Chapter1, save.lastCheckpoint) >= 0;
                    break;
                case Chapter2Button:
                    button.interactable = Array.IndexOf(Scenes.Chapter2, save.lastCheckpoint) >= 0;
                    break;
                case LoadButton:
                    button.interactable = true;
                    break;
            }
        }
    }
}
