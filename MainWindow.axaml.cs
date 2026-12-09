using System;
using Avalonia.Controls;
using Avalonia.Input;
using Avalonia.Interactivity;
using TaskManager.Models;
using TaskManager.Services;

namespace TaskManager;

/// <summary>Головне вікно: лише обробники подій GUI, уся логіка — у TaskService.</summary>
public partial class MainWindow : Window
{
    private readonly TaskService _service = new();

    public MainWindow()
    {
        InitializeComponent();

        TaskList.ItemsSource = _service.Tasks;
        _service.Changed += (_, _) => UpdateCounter();   // лічильник оновлюється автоматично
        UpdateCounter();
    }

    // ---------- обробники подій ----------

    private void AddButton_Click(object? sender, RoutedEventArgs e) => AddTask();

    private void TaskInput_KeyDown(object? sender, KeyEventArgs e)
    {
        if (e.Key == Key.Enter)
        {
            AddTask();
        }
    }

    private void ToggleDoneButton_Click(object? sender, RoutedEventArgs e)
    {
        if (TaskList.SelectedItem is TaskItem task)
        {
            _service.ToggleDone(task);
            ErrorText.Text = string.Empty;
        }
        else
        {
            ErrorText.Text = "Спочатку виберіть завдання у списку.";
        }
    }

    private void DeleteButton_Click(object? sender, RoutedEventArgs e)
    {
        if (TaskList.SelectedItem is TaskItem task)
        {
            _service.Remove(task);
            ErrorText.Text = string.Empty;
        }
        else
        {
            ErrorText.Text = "Спочатку виберіть завдання у списку.";
        }
    }

    // ---------- допоміжні методи ----------

    private void AddTask()
    {
        try
        {
            _service.Add(TaskInput.Text ?? string.Empty);
            TaskInput.Text = string.Empty;
            ErrorText.Text = string.Empty;
        }
        catch (ArgumentException ex)
        {
            ErrorText.Text = ex.Message;   // перевірка порожнього введення
        }

        TaskInput.Focus();
    }

    private void UpdateCounter() =>
        CounterText.Text = $"Невиконаних: {_service.PendingCount} з {_service.Tasks.Count}";
}
