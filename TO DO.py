from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from .models import Task


class TaskAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.list_url = reverse('task-list')  # from router
        self.task = Task.objects.create(title="Read book", completed=False)

    def test_create_task(self):
        """Test creating a task"""
        data = {"title": "Buy milk", "completed": False}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 2)
        self.assertEqual(Task.objects.last().title, "Buy milk")

    def test_list_tasks(self):
        """Test listing all tasks"""
        response = self.client.get(self.list_url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)  # 1 task created in setUp
        self.assertEqual(response.data[0]['title'], "Read book")

    def test_retrieve_task(self):
        """Test retrieving a single task"""
        url = reverse('task-detail', args=[self.task.id])
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], "Read book")

    def test_update_task(self):
        """Test updating a task"""
        url = reverse('task-detail', args=[self.task.id])
        data = {"title": "Read updated book", "completed": True}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertEqual(self.task.title, "Read updated book")
        self.assertTrue(self.task.completed)

    def test_delete_task(self):
        """Test deleting a task"""
        url = reverse('task-detail', args=[self.task.id])
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Task.objects.count(), 0)
